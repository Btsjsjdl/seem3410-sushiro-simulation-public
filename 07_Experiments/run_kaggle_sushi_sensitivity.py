"""Profile Kaggle sushi reservations and run a matched input sensitivity."""

import argparse
from collections import Counter
import csv
from datetime import datetime
from io import TextIOWrapper
import json
from pathlib import Path
from zipfile import ZipFile

from run_study import MODEL, config_for, digest, environment_batch, summarize, write_csv


SCENARIO = "KAGGLE_SUSHI_BOOKING_MIX"
METRICS = ("persons_served_close", "mean_wait_size_1_2_min", "mean_wait_size_3_4_min")
START_MINUTE = 17 * 60 + 30
BLOCK_SLOTS = (4, 8, 4)


def profile(archive):
    """Use dinner bookings at stores explicitly categorized as Sushi."""
    block_counts = [0, 0, 0]
    size_counts = Counter()
    screened = Counter()
    store_dates = set()
    stores = set()
    first = last = None
    selected_keys = set()
    with ZipFile(archive) as bundle:
        with TextIOWrapper(bundle.open("hpg_store_info.csv"), encoding="utf-8") as stream:
            sushi = {r["hpg_store_id"] for r in csv.DictReader(stream)
                     if r["hpg_genre_name"] == "Sushi"}
        with TextIOWrapper(bundle.open("hpg_reserve.csv"), encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                store = row["hpg_store_id"]
                if store not in sushi:
                    continue
                screened["sushi_rows"] += 1
                try:
                    visit = datetime.fromisoformat(row["visit_datetime"])
                    booked = datetime.fromisoformat(row["reserve_datetime"])
                    size = int(row["reserve_visitors"])
                except (TypeError, ValueError):
                    screened["invalid_fields"] += 1
                    continue
                elapsed = visit.hour * 60 + visit.minute - START_MINUTE
                if not 0 <= elapsed < 240:
                    screened["outside_window"] += 1
                    continue
                if booked > visit:
                    screened["booked_after_visit"] += 1
                    continue
                if not 1 <= size <= 6:
                    screened["out_of_scope_size"] += 1
                    continue
                key = (store, visit, booked, size)
                if key in selected_keys:
                    screened["repeated_field_tuple_retained"] += 1
                selected_keys.add(key)
                block_counts[0 if elapsed < 60 else 1 if elapsed < 180 else 2] += 1
                size_counts[size] += 1
                day = visit.date()
                first = day if first is None else min(first, day)
                last = day if last is None else max(last, day)
                stores.add(store)
                store_dates.add((store, day))
    total = sum(block_counts)
    if not total:
        raise ValueError("No valid sushi dinner bookings in the archive")
    return dict(source_archive_sha256=digest(archive), sushi_stores_in_metadata=len(sushi),
                selected_stores=len(stores), selected_store_dates=len(store_dates),
                first_visit_date=str(first), last_visit_date=str(last), selected_bookings=total,
                screen_counts=dict(screened), counts_by_block=block_counts,
                counts_by_size=[size_counts[s] for s in range(1, 7)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Kaggle source archive to profile")
    parser.add_argument("--profile", type=Path, help="Previously extracted aggregate profile")
    parser.add_argument("--output", type=Path, required=True, help="New results directory")
    args = parser.parse_args()
    if (args.archive is None) == (args.profile is None):
        parser.error("Provide exactly one of --archive and --profile")
    if args.output.exists():
        parser.error("Choose a new results directory")
    data = profile(args.archive) if args.archive else json.loads(args.profile.read_text())
    spec = json.loads((MODEL / "configs/scenarios.json").read_text(encoding="utf-8"))
    base = config_for(spec["environments"][0], spec["policies"][0])
    base_bookings = sum(n * mean for n, mean in zip(BLOCK_SLOTS, base.reservation_Slot_means))
    total = data["selected_bookings"]
    if total <= 0 or sum(data["counts_by_block"]) != total or sum(data["counts_by_size"]) != total:
        raise ValueError("Inconsistent booking totals")
    env = dict(scenario_id=SCENARIO, overrides=dict(
        reservation_Slot_means=[base_bookings * count / total / n
                                for count, n in zip(data["counts_by_block"], BLOCK_SLOTS, strict=True)],
        reservation_size_probs=[count / total for count in data["counts_by_size"]],
    ))
    replications = list(range(1000, 1160))
    rows, fingerprints = environment_batch((spec, env, replications))
    _, contrasts, _ = summarize(rows)
    args.output.mkdir(parents=True)
    (args.output / "booking_profile.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (args.output / "run_manifest.json").write_text(json.dumps(dict(
        scenario=env, expected_bookings_per_evening=base_bookings, master_seed=spec["master_seed"],
        replication_ids=replications, policy_runs=len(rows),
        model_config_sha256=digest(MODEL / "configs/scenarios.json"),
    ), indent=2) + "\n", encoding="utf-8")
    keys = ("rep_id", "policy_id", *METRICS, "input_sha256", "cohort_sha256")
    write_csv(args.output / "replication_metrics.csv", [{key: r[key] for key in keys} for r in rows])
    write_csv(args.output / "paired_contrasts.csv", [r for r in contrasts if r["metric"] in METRICS])
    print(f"{total} bookings from {data['selected_stores']} sushi stores. "
          f"Ran {len(rows)} policies across {len(fingerprints)} matched sets.")


if __name__ == "__main__":
    main()
