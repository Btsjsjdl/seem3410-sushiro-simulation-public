# Sushiro Course Expansion Results

The 160 matched synthetic evenings support the original throughput and
small-party waiting trade-off. Under the added patience assumption, A and B
still seat more people than Reference. B gives up an estimated 0.73 admissions
per evening relative to A and loses fewer small parties to abandonment.
The paired 95% interval for A's throughput lead over B spans zero.

## S8 Small-party Abandonment

`S8_ABANDONMENT` gives newly eligible size 1-2 parties an exponential
patience clock with a synthetic mean of 90 minutes. The values below give
replication means. The two percentages use newly eligible small parties as
the denominator, with outcomes through minute 330.

| Policy | People seated before minute 240 | Small parties seated (%) | Small parties abandoned (%) | Small-party mean wait if seated (min) |
| --- | ---: | ---: | ---: | ---: |
| Reference | 240.97 | 80.27 | 17.24 | 14.03 |
| A | 247.86 | 76.94 | 20.71 | 16.79 |
| B | 247.13 | 77.88 | 19.75 | 16.18 |
| Original safeguard | 238.64 | 82.49 | 15.01 | 12.32 |

Relative to Reference, A seats 6.89 more people per evening, with a paired
95% interval of [5.92, 7.85]. B seats 6.16 more [5.17, 7.14]. A's estimated
lead over B falls from 1.49 in Base to 0.73 [-0.08, 1.55] in S8. The paired
change in that lead is -0.76 [-1.71, 0.19]. A loses an additional 0.96
percentage points of small parties to abandonment compared with B
[0.53, 1.39]. The original safeguard loses 2.34 evening admissions relative
to Reference [-3.43, -1.25] and lowers small-party abandonment by 2.23
percentage points [-2.87, -1.59].

Among parties who remain to be seated, mean small-party waits are shorter in
S8. That comparison uses a different set of seated parties, so read it
alongside the drop in the fraction of small parties seated. The intervals
capture variation across synthetic evenings at the chosen parameters.
[Cell means](cell_means.csv) and [paired results](paired_contrasts.csv).

## E1 Nominal Capacity

Under the fixed nominal assignment, offered dining and cleaning work rises to
84.39 seat-equivalents against a 56-seat layout in the `[60,180)` demand block.

| Minutes | Counter seats | Four-seat booths | Six-seat booths | Whole layout | Cleaning crew |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0-60 | 118% | 98% | 130% | 109% | 57% |
| 60-180 | 163% | 135% | 180% | 151% | 78% |
| 180-240 | 102% | 84% | 112% | 94% | 49% |

These are workload-to-capacity ratios by demand block. For instance, peak
size 5-6 demand is 0.0691 parties/minute, or 3.59 equivalent six-seat booths
after adding cleaning, against two booths. The DES models compatible
alternatives, counter adjacency, carry-in work and timing.
[Workload calculations](e1_nominal_workload.csv).

## E2 Safeguard Factorial

Moving the eligible-wait trigger from 15 to 25 minutes seats 4.72 more people
[3.83, 5.61] and lengthens the small-party conditional wait by 3.62 minutes
[3.34, 3.90], averaging over two bypass limits. Moving the bypass limit from
2 to 4 seats 1.05 more people [0.52, 1.59] and adds 0.37 minutes to the
small-party wait [0.22, 0.52]. The estimated interaction on throughput is
0.25 people [-0.23, 0.72]. The wait interaction for small parties is 0.13
minutes [0.02, 0.24] on the course's half-difference scale, a small effect
at the tested levels. Both thresholds are evaluated at booth allocation.
[Factorial intervals for four metrics](e2_factorial_effects.csv).

## E3 Decision Figures

- All seven tested Base settings are on the two-metric frontier of sample
  means. B lies between Reference and A, trading 1.49 fewer admissions for
  4.50 fewer minutes of conditional small-party wait relative to A.
  [Wait and throughput frontier](figures/pareto_wait_vs_throughput.png).
- The larger threshold effects show up across the heatmap. For example,
  the original 4-bypass, 25-minute setting seats 231.91 people with a
  conditional small-party wait of 16.13 minutes. At 4 bypasses and 15
  minutes the corresponding means are 226.94 and 12.38.
  [Safeguard heatmap](figures/safeguard_heatmap.png).
- The active queue peaks in minutes 180-195 for all four original policies.
  It averages 26.5-27.6 active parties in that bin.
  [Evening queue trajectory](figures/peak_queue_trajectory.png).

## Verification

All 1,760 runs passed party and seat-minute conservation. Each of the 640
matched Base replays reproduced all 79 saved fields. The run checked
hashes of the ten accepted numerical CSVs, six simulator source files,
the original config, both manifests and the production plan. The original
75 model tests and all 16 verification tests passed, including the 10 new
expansion cases. The independent CSV audit recomputed 66 cell summaries,
101 paired contrasts and 12 factorial effects. It checked all seven
frontier points and 10,240 per-replication queue bins. Each production
PNG received a visual check. A fresh run reproduced all eight numerical
CSVs and all six PNG/SVG files byte for byte.
[Methods and rerun commands](../../COURSE_EXPANSION.md) and
[production manifest](run_manifest.json).
