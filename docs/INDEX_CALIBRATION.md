# ARDI index design and calibration

> Part of *The AI Resilience Debt Manifesto* · v0.2.0 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 20. ARDI design and calibration

ARDI should express distance from resilience requirements, not a universal safety percentage. The 69 metrics constitute a catalogue: some are inputs, others outputs, constraints or economic variables. They are not all automatically aggregated.

### Candidate formula, not final

For a benefit metric $`m`$ with target $`T`$ and lower bound $`L < T`$:

```math
d = \operatorname{clip}\!\left(\frac{T - m}{T - L},\; 0,\; 1\right)
```

For a cost metric with target $`T`$ and upper bound $`U > T`$:

```math
d = \operatorname{clip}\!\left(\frac{m - T}{U - T},\; 0,\; 1\right)
```

 For variables with acceptable intervals, use distance from the interval. For binary requirements, 0 if demonstrated, 1 if unmet; unknown is reported separately.

For each block $`b`$, over eligible measures with evidence:

```math
\mathrm{ARDI}_b = 100 \times \frac{\sum_i w_i d_i}{\sum_i w_i}, \qquad c_b = \frac{\sum \text{observed weights}}{\sum \text{eligible weights}}
```

where $`c_b`$ is the evidence coverage. If $`c_b`$ is insufficient, do not calculate the index. The vector of blocks, worst critical deficit and uncertainties are primary outcomes. A global index is secondary and published only after calibration and validation of weights.

| **Design example** | **Value** |
|---|---|
| Coverage target 100%, lower bound 60%, actual 80% | $`d = \frac{100 - 80}{100 - 60} = 0.50`$ |
| RTO target 4 h, upper bound 12 h, actual 8 h | $`d = \frac{8 - 4}{12 - 4} = 0.50`$ |
| Critical component without qualified substitute | Critical veto even if aggregate index is favorable. |
| Unmeasured metric | Unknown; reduce evidence coverage. |

### Historical weights

The initial prototype had six weights (25% coverage, 20% redundancy, 20% autonomy, 15% architecture, 10% freshness, 10% generational continuity). It is retained as a provisional antecedent, not automatically applicable to the expanded catalogue. Do not extrapolate these weights to the 69 metrics or change weights without evidence.

## 21. Calibration and double-counting control

| **Step** | **Action and criterion** |
|---|---|
| Selection | Exclude redundant outcomes and decision variables from composite; retain separate economic dashboard. |
| Reliability | Calibrated rubrics, repeated tests, inter-rater agreement, explicit missing data. |
| Sensitivity | Vary weights, thresholds, scenarios and periods; examine ranking stability. |
| Validity | Test whether metrics predict actual recovery and losses, not only correlations between indicators. |
| Redundancy | Causal map and association analysis; select representative measures, separate causes from consequences. |
| Fairness | Check differences by role, context and resources; avoid measures that incentivize surveillance or unproductive work. |
| Governance | Version weights and thresholds, record approval, recalculate comparable history where appropriate. |

### Example causal pathway

Lower mentoring exposure (B2-10) → lower demonstrated transfer (B2-11) → lower skill coverage (B2-02) → longer recovery time (B5-01) → higher annual expected loss (B8-03). Report all for diagnosis, but do not add the loss five times. Reskilling, principal and interest costs must use an item register with unique IDs.

Calibration should include processes with different degrees of dependency and criticality, and organizations at different maturity levels. Compare equal, expert-derived and data-derived weights; document intervals and stability. If a useful index cannot be established, retain the gap vector and vetoes rather than force a synthetic number.
