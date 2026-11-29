"""Recreate class-wait and paired window-admission charts from numerical CSVs."""
import argparse
import csv
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, default=Path("results/accepted/production"))
    parser.add_argument("--output", type=Path, default=Path("results/figures"))
    args = parser.parse_args()
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    with (args.results / "summary_metrics.csv").open(encoding="utf-8") as stream:
        summaries = list(csv.DictReader(stream))
    with (args.results / "paired_contrasts.csv").open(encoding="utf-8") as stream:
        contrasts = list(csv.DictReader(stream))
    args.output.mkdir(parents=True, exist_ok=True)
    policies = ["FCFS_COMPAT", "BOOTH_VARIANT_A", "BOOTH_VARIANT_B", "BOOTH_SAFEGUARD_FAIRNESS"]
    colors = ["#53585E", "#BC3346", "#168071", "#A66A15"]
    labels = ["Reference", "A", "B", "Safeguard"]
    data = {r["policy_id"]: r for r in summaries if r["scenario_id"] == "ENV_SYNTH_BASE_V1"}
    fig, ax = plt.subplots(figsize=(10, 5.6))
    x = np.arange(3)
    for idx, policy in enumerate(policies):
        metrics = ["mean_wait_size_1_2_min", "mean_wait_size_3_4_min", "mean_wait_size_5_6_min"]
        vals = [float(data[policy][m + "_mean"]) for m in metrics]
        widths = [float(data[policy][m + "_half_width"]) for m in metrics]
        ax.bar(x + (idx - 1.5) * .19, vals, width=.18, yerr=widths, capsize=3,
               color=colors[idx], label=labels[idx])
    ax.set_xticks(x, ["Size 1-2", "Size 3-4", "Size 5-6"])
    ax.set_ylabel("Conditional mean check-in wait (min/party)")
    ax.set_title("Synthetic base evening; marginal 95% intervals")
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.output / "class_waits.png", dpi=170)
    plt.close(fig)
    envs = list(dict.fromkeys(r["scenario_id"] for r in summaries))
    fig, ax = plt.subplots(figsize=(11, 6))
    for idx, policy in enumerate(policies[1:3]):
        match = {r["scenario_id"]: r for r in contrasts
                 if r["proposal_policy"] == policy and r["baseline_policy"] == "FCFS_COMPAT"
                 and r["metric"] == "persons_served_close"}
        ax.errorbar([float(match[e]["diff_mean"]) for e in envs],
                    np.arange(len(envs)) + (idx - .5) * .2,
                    xerr=[float(match[e]["diff_half_width"]) for e in envs],
                    fmt="o", capsize=3, color=colors[idx + 1], label=labels[idx + 1])
    ax.set_yticks(np.arange(len(envs)), envs)
    ax.invert_yaxis()
    ax.axvline(0, color="#666666", linewidth=1)
    ax.set_xlabel("Window persons seated, proposal minus reference")
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.output / "paired_window_people.png", dpi=170)
    plt.close(fig)
    print(f"Created two figures in {args.output}")


if __name__ == "__main__":
    main()
