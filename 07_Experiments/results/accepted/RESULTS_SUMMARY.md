# Accepted Synthetic Scenario Results

Master seed 20261106; 160 disjoint production replications per cell.
No branch observations, parameter fitting or empirical validation.
Source: production CSVs and verification receipts; values below are rounded only for display.

| Policy | Conditional new-cohort mean wait (min/party) | People by 240, incl carry-in | People by 330, incl carry-in | Unfinished admitted parties at 330 |
| --- | ---: | ---: | ---: | ---: |
| Reference | 37.23 | 240.12 | 303.81 | 5.26 |
| A | 37.44 | 249.28 | 307.18 | 4.67 |
| B | 37.47 | 247.79 | 306.66 | 4.78 |
| Safeguard | 34.90 | 231.91 | 296.11 | 6.67 |

Paired marginal 95% intervals, proposal minus reference.

| Policy | Metric | Mean difference | Lower | Upper | Valid pairs |
| --- | --- | ---: | ---: | ---: | ---: |
| A | mean_wait_checkin_min | 0.20 | -0.19 | 0.59 | 160 |
| A | mean_wait_size_1_2_min | 12.02 | 10.72 | 13.33 | 160 |
| A | mean_wait_size_3_4_min | -14.82 | -16.08 | -13.56 | 160 |
| A | persons_served_close | 9.16 | 8.22 | 10.10 | 160 |
| A | all_cohort_elig_delay_min | -0.44 | -0.76 | -0.12 | 160 |
| A | restricted_elig_delay_min | -0.51 | -0.80 | -0.22 | 160 |
| A | unfinished_at_drain_count | -0.58 | -0.79 | -0.37 | 160 |
| B | mean_wait_checkin_min | 0.23 | -0.13 | 0.59 | 160 |
| B | mean_wait_size_1_2_min | 7.53 | 6.56 | 8.49 | 160 |
| B | mean_wait_size_3_4_min | -8.55 | -9.37 | -7.73 | 160 |
| B | persons_served_close | 7.67 | 6.78 | 8.55 | 160 |
| B | all_cohort_elig_delay_min | -0.32 | -0.60 | -0.04 | 160 |
| B | restricted_elig_delay_min | -0.41 | -0.66 | -0.16 | 160 |
| B | unfinished_at_drain_count | -0.47 | -0.68 | -0.27 | 160 |
| Safeguard | mean_wait_checkin_min | -2.33 | -2.79 | -1.87 | 160 |
| Safeguard | mean_wait_size_1_2_min | -9.63 | -10.89 | -8.37 | 160 |
| Safeguard | mean_wait_size_3_4_min | 8.31 | 6.84 | 9.78 | 160 |
| Safeguard | persons_served_close | -8.21 | -9.63 | -6.79 | 160 |
| Safeguard | all_cohort_elig_delay_min | -0.22 | -0.52 | 0.07 | 160 |
| Safeguard | restricted_elig_delay_min | -0.12 | -0.40 | 0.17 | 160 |
| Safeguard | unfinished_at_drain_count | 1.41 | 1.15 | 1.67 | 160 |

Seated-only waits condition on seating by minute 330. Ticket exposure ends at
seating, administrative cancellation or follow-up. Restricted delay retains
the full remaining follow-up penalty for a party not seated. Neither metric
identifies real abandonment or eventual waiting to service.

The sensitivity grid identifies scenario trade-offs, not a continuous
switching threshold or universally preferred policy. A/B remains an owner choice.

Precision goals met: 70/72.
Unmet goals remain in the precision receipt. More simulation cannot establish branch validity.
