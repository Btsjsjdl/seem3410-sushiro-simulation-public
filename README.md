# SEEM3410 Sushiro seating simulation

This Python discrete-event simulation compares booth allocation rules in a
Sushiro-motivated evening. The layout, demand and operating parameters are
synthetic assumptions. Results describe the modeled scenarios.

The Base study compares earliest-compatible seating, booth rules A and B, and
a safeguard. S8 adds exponential patience with a mean of 90 minutes for newly
eligible parties of one or two. Matched replications compare policy outcomes
under common generated inputs. The reported measurement window is 240 minutes,
with cohort follow-up through minute 330.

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

## Reproduce the sushi booking sensitivity

The *Recruit Restaurant Visitor Forecasting* dataset on Kaggle provides
scheduled visit times and booked party sizes. This sensitivity uses 1,014
bookings of sizes 1–6 in the 17:30–21:30 window at stores categorized as Sushi.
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

## Attribution

The project uses original Python code and synthetic data. SEEM3410 course
materials informed the simulation and comparison methods. OpenAI Codex and
ChatGPT assisted with design, code, verification, analysis and drafting.
