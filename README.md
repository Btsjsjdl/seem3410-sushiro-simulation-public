# SEEM3410 Sushiro seating simulation

This Python discrete-event simulation compares booth allocation rules during
a Sushiro-style dinner rush. Base and S1-S8 use assumed inputs. A separate
run uses Japanese sushi reservations to set two booking inputs.

The Base study compares earliest-compatible seating, booth rules A and B, and
a safeguard. S8 adds exponential patience with a mean of 90 minutes for newly
eligible parties of one or two. Matched replications compare policy outcomes
under common generated inputs. The reported measurement window is 240 minutes,
with cohort follow-up through minute 330.

| Rule | How the host chooses a party for a ready booth |
| --- | --- |
| Reference (Earliest fit) | Call the first eligible party that fits. |
| A (Queue-wide) | Call the first fitting party of size 3-6 from the entire queue, then fall back to earliest fit. |
| B (Front-first) | Look for a fitting party of size 3-6 in the first three positions. If none fits, look farther back for a fitting party of size 4-6. If both searches fail, call the first party that fits. |
| Safeguard | Give a fitting party of size 1-2 priority at four compatible bypasses or 25 minutes since eligibility. Otherwise apply A. |

The four-hour count includes parties already waiting at the start who get
seated during the window. The waiting measure covers newly eligible parties
seated by minute 330.

## Requirements

Use Python 3.13 and install the versions in `requirements-figures.txt`. The
saved manifests record the environment used for the reported results.

```text
python -m pip install -r requirements-figures.txt
python -B -m unittest discover -s 06_Model/tests -p "test_*.py"
python -B -m unittest discover -s 09_Verification -p "test_course_expansion*.py"
```

## Reproduce the experiments

Run from this directory. Each output directory must be new.

```text
python -B 07_Experiments/run_study.py --output-dir rerun/base
python -B 09_Verification/verify_statistics.py --results rerun/base/production --output rerun/base/statistics_receipt.json
python -B 07_Experiments/plot_results.py --results rerun/base/production --output rerun/base/figures
python -B 07_Experiments/run_course_expansion.py --accepted 07_Experiments/results/accepted --output rerun/expansion
python -B 09_Verification/verify_course_expansion.py rerun/expansion
python -B 07_Experiments/plot_course_expansion.py --results rerun/expansion
```

The original study uses master seed `20261106`, pilot IDs 0-9 and production
IDs 1000-1159. The S8 and factorial study uses the same seed and production
IDs. The S8 command checks saved baseline hashes and reproduces the original
Base policy rows. Full runs can take time. Add `--replications 2` to the
expansion command for a smoke test, whose outputs will differ from the
reported 160-set study.

`07_Experiments/results/accepted` and `07_Experiments/results/course_expansion`
contain the saved numerical evidence. The first contains the original study
and the second the S8 and course analyses. The manifests record checksums,
input configuration and replication IDs. The ZIP is a snapshot of this release.

## Sushi booking sensitivity

The [Recruit Restaurant Visitor Forecasting dataset](https://www.kaggle.com/datasets/anvesh525/recruit-restaurant-visitor-forecasting-data)
provides scheduled visit times and booked party sizes. This sensitivity uses
1,014 bookings of sizes 1-6 for visits from 17:30 to before 21:30 at 11
Japanese sushi restaurants. The selected visits span January 2016 to May 2017.
The time shares redistribute the same 33.2 expected bookings per evening.
The Base assumptions supply walk-in arrivals, physical check-ins and
departures. The booking-time distribution and party mix vary together.

```text
python -B 07_Experiments/run_kaggle_sushi_sensitivity.py --profile 07_Experiments/results/kaggle_sushi/booking_profile.json --output rerun/kaggle_sushi
```

Use `--archive` instead of `--profile` to recompute the counts directly from
the Kaggle archive `anvesh525/recruit-restaurant-visitor-forecasting-data`.
The archive contains `hpg_reserve.csv` and `hpg_store_info.csv`. The packaged
profile records its checksum and the selection counts. The saved sensitivity
outputs are under `07_Experiments/results/kaggle_sushi`.
Across 160 matched evenings, B seats 8.35 more people than Reference
(paired 95% CI [7.15, 9.55]) and adds 10.30 minutes to seated small-party
waits (paired 95% CI [9.27, 11.33]). The separate S8 experiment keeps the
original Base booking inputs and varies patience.

## Attribution

SEEM3410 course materials informed the simulation and comparisons.
OpenAI Codex and ChatGPT assisted with design, coding, testing and analysis.
