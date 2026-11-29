"""Render the finite design frontier, safeguard heatmap and queue trajectory."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle


INK, MUTED, GRID = "#1F2430", "#535D71", "#E6E8F0"
BLUE, ORANGE = "#2E4780", "#804126"
STYLES = {
    "Reference": ("#464C55", "o", "-"),
    "A": ("#CC6F47", "^", "--"),
    "B": (ORANGE, "s", "-."),
    "Safeguard": (BLUE, "D", ":"),
}


def table(results, manifest, name):
    path = results / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != manifest["output_sha256"][name]:
        raise ValueError(f"Result hash mismatch: {name}")
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def headline(fig, title, subtitle, footnote, x=0.12):
    fig.text(x, 0.95, title, va="top", fontsize=17, weight="bold", color=INK)
    fig.text(x, 0.865, subtitle, va="top", fontsize=10, color=MUTED)
    fig.text(x, 0.05, footnote, fontsize=9, color=MUTED)


def save(fig, output, name):
    fig.savefig(output / f"{name}.png", dpi=190)
    fig.savefig(output / f"{name}.svg", metadata={"Date": None})
    plt.close(fig)


def frontier_plot(rows, output, sample):
    fig, ax = plt.subplots(figsize=(8.6, 4.75))
    fig.subplots_adjust(left=.12, right=.96, top=.79, bottom=.21)
    headline(fig, "Small-party waits and evening throughput",
             f"Synthetic base evening | {sample} matched sets | waits among parties seated by minute 330",
             "Dashed line joins non-dominated point estimates. The heatmap lists all safeguard settings.")
    frontier = sorted((float(r["small_wait_min"]), float(r["people_seated"])) for r in rows
                      if r["on_frontier"] == "True")
    ax.plot(*zip(*frontier), linestyle="--", color="#7A828F", linewidth=1.35, zorder=1)
    for row in rows:
        name, x, y = row["policy"], float(row["small_wait_min"]), float(row["people_seated"])
        if name not in STYLES:
            ax.scatter(x, y, marker="D", s=40, facecolors="#FFFFFF", edgecolors=BLUE, zorder=3)
            continue
        color, marker, _ = STYLES[name]
        ax.scatter(x, y, marker=marker, s=58, color=color, edgecolors="white", linewidth=0.7, zorder=4)
        offset = {"A": (-10, 8), "B": (-11, 8), "Reference": (9, -5), "Safeguard": (10, -16)}[name]
        label = "Original safeguard" if name == "Safeguard" else name
        ax.annotate(label, (x, y), xytext=offset, textcoords="offset points",
                    ha="right" if offset[0] < 0 else "left", fontsize=10, color=INK)
    ax.set(xlabel="Mean check-in wait for seated 1-2-person parties (min)",
           ylabel="People seated before minute 240")
    ax.grid(color=GRID, linewidth=.8)
    ax.set_axisbelow(True)
    ax.margins(x=.12, y=.19)
    save(fig, output, "pareto_wait_vs_throughput")


def heatmap_plot(rows, design, output, sample):
    labels_by_pair = {tuple(pair): name for name, pair in design.items()}
    bypass = sorted({p[0] for p in labels_by_pair})
    wait = sorted({p[1] for p in labels_by_pair})
    cells = {(row["policy"], row["metric"]): float(row["mean"])
             for row in rows if row["environment"] == "Base" and row["mean"]}
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.6))
    fig.subplots_adjust(left=.12, right=.93, top=.73, bottom=.23, wspace=.26)
    headline(fig, "Safeguard thresholds: waiting and throughput",
             f"Synthetic base evening | {sample} matched sets per cell | the first threshold reached qualifies",
             "Outline = original safeguard. The wait panel includes only parties seated by minute 330.")
    for i, (ax, metric, title, pale, mid) in enumerate(zip(
        axes, ("mean_wait_size_1_2_min", "persons_served_close"),
        ("Small-party mean wait (min)", "People seated before minute 240"),
        ("#EAF1FE", "#FFEDDE"), ("#A3BEFA", "#F0986E"),
    )):
        data = [[cells[labels_by_pair[(b, t)], metric] for t in wait] for b in bypass]
        cmap = LinearSegmentedColormap.from_list("level", [pale, mid])
        image = ax.imshow(data, cmap=cmap, aspect="auto", interpolation="none")
        for y, b in enumerate(bypass):
            for x, t in enumerate(wait):
                ax.text(x, y, f"{data[y][x]:.2f}", va="center", ha="center",
                        fontsize=13, color=INK, weight="bold")
                if labels_by_pair[(b, t)] == "Safeguard":
                    ax.add_patch(Rectangle((x - .45, y - .45), .9, .9,
                                           fill=False, edgecolor=INK, linewidth=1.5))
        ax.set_title(title, fontsize=11, loc="left", pad=10)
        ax.set_xticks(range(len(wait)), [f"{t:g}" for t in wait])
        ax.set_yticks(range(len(bypass)), [str(b) if i == 0 else "" for b in bypass])
        ax.set_xlabel("Eligible-wait threshold (min)")
        ax.set_xticks([.5], minor=True)
        ax.set_yticks([.5], minor=True)
        ax.grid(which="minor", color="white", linewidth=2)
        ax.tick_params(which="both", length=0)
        fig.colorbar(image, ax=ax, shrink=.94, pad=.045, aspect=19)
    axes[0].set_ylabel("Compatible-booth bypass threshold")
    save(fig, output, "safeguard_heatmap")


def trajectory_plot(rows, output, sample):
    bins = {(row["policy"], int(row["start_min"]), int(row["end_min"])): float(row["mean"])
            for row in rows}
    windows = sorted({(start, end) for _, start, end in bins})
    edges = [windows[0][0], *(end for _, end in windows)]
    fig, ax = plt.subplots(figsize=(8.6, 4.75))
    fig.subplots_adjust(left=.12, right=.96, top=.73, bottom=.22)
    headline(fig, "Active queue through the evening peak",
             f"Synthetic base evening | {sample} matched sets | {edges[1] - edges[0]}-minute time averages",
             "Shading marks the high-arrival block. The active queue excludes open offers and skipped tickets.")
    ax.axvspan(60, 180, color="#EAF1FE", alpha=.75, zorder=0)
    for name, (color, _, line) in STYLES.items():
        ax.stairs([bins[name, *w] for w in windows], edges, label=name, baseline=None,
                  color=color, linestyle=line, linewidth=2)
    ax.set(xlim=(edges[0], edges[-1]), ylim=(0, None),
           xlabel="Minutes after 17:30 (illustrative)", ylabel="Mean active eligible parties")
    ax.set_xticks([0, 60, 120, 180, 240])
    ax.yaxis.grid(color=GRID, linewidth=.8)
    ax.set_axisbelow(True)
    ax.legend(ncol=4, loc="lower left", bbox_to_anchor=(0, 1.015), frameon=False,
              borderaxespad=0, handlelength=2.6)
    save(fig, output, "peak_queue_trajectory")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    results = args.results
    manifest = json.loads((results / "run_manifest.json").read_text(encoding="utf-8"))
    points = table(results, manifest, "e3_pareto_points.csv")
    means = table(results, manifest, "cell_means.csv")
    queues = table(results, manifest, "e3_queue_trajectory.csv")
    sample = len(manifest["replication_ids"])
    output = args.output or results / "figures"
    output.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "axes.spines.top": False, "axes.spines.right": False, "axes.labelcolor": INK,
        "axes.edgecolor": "#9BA3B4", "text.color": INK, "xtick.color": INK,
        "ytick.color": INK, "svg.hashsalt": "seem3410-course-expansion",
    })
    frontier_plot(points, output, sample)
    heatmap_plot(means, manifest["factorial_cells"], output, sample)
    trajectory_plot(queues, output, sample)
    print(f"Rendered three figures as PNG and SVG in {output}")


if __name__ == "__main__":
    main()
