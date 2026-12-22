# Economic model (principles)

> Part of *The AI Resilience Debt Manifesto* · v0.2.1 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 13. Economic model: principal, interest and ROI

Compare alternative strategies using the same horizon, quality, scope, demand and accounting basis. Measure AI costs, controls, staffing, training, review, opportunity costs, losses and residual capacity. Do not count the same effect twice.

| **Measure** | **Definition / formula** |
|---|---|
| ARD principal | Minimum feasible incremental cost of closing current gaps to targets. Not necessarily an accounting liability. |
| ARD interest | Recurring additional cost attributable to persistent gaps (rework, adaptation, lost efficiency). |
| Annual expected loss | $`\mathbb{E}[L]`$; for independent additive events, $`\sum_j \lambda_j\,\mathbb{E}[M_j]`$ (frequency × mean loss). |
| NPV of strategy x | $`\mathrm{NPV}_x = \sum_t \dfrac{B_t - C_t - \mathbb{E}[L^{\text{res}}_t]}{(1+r)^t}`$; include investment at $`t = 0`$. |
| Resilience ROI | $`\dfrac{\mathrm{PV}_{\text{avoided losses}} + \mathrm{PV}_{\text{incr. opportunity}} - \mathrm{PV}_{\text{add. controls}}}{\mathrm{PV}_{\text{add. controls}}}`$ |
| Adjusted AI ROI | $`\dfrac{\mathrm{PV}_{\text{AI benefits}} - \mathrm{PV}_{\text{AI + resilience costs}} - \mathrm{PV}_{\text{residual losses}}}{\mathrm{PV}_{\text{defined costs or investment}}}`$ |

### Simple break-even example

A possible annual event has probability p = 10%, with a €3m loss without the control and €0.5m with the control. Additional recurring investment is €150,000/year. Expected avoided loss: 0.10 × €2.5m = €250,000. Net benefit: €100,000; annual ROI: 66.7%. Threshold $`p^* = 150{,}000 / 2{,}500{,}000 = 6\%`$.

| **Annual p** | **Avoided loss** | **Net benefit** | **ROI** |
|---|---|---|---|
| 2% | €50,000 | −€100,000 | −66.7% |
| 6% | €150,000 | €0 | 0% |
| 10% | €250,000 | €100,000 | 66.7% |
| 20% | €500,000 | €350,000 | 233.3% |

Illustrative simulation, not an estimate of actual frequency. ROI does not override extreme-risk limits or legal obligations.

## 14. Four financial scenarios (I)

The scenarios compare an uncontrolled-dependence strategy with one that maintains capabilities and alternatives. Figures are assumptions, not observed cases or promises of savings. Incidents may occur in both; the principal mechanism studied is the difference in recovery and consequences.

### 1 · Intellectual decapitalization

A company starts with 100 engineers, cuts 60 positions and freezes junior recruitment. After several years, five seniors leave, the last people with deep knowledge of certain subsystems. Effort shifts towards recovering knowledge and projects are delayed.

| **Item (€m)** | **Uncontrolled** | **Managed** |
|---|---|---|
| Knowledge recovery | 1.20 | 0.15 |
| Delays and lost opportunities | 1.80 | 0.25 |
| Total | 3.00 | 0.40 |

Difference: €2.60m. Mechanisms: redundancy, representative practice, understood documentation, succession and proven substitution. Measure B1/B2/B7.

### 2 · Operational paralysis

An e-commerce update introduces cross-system incompatibilities. The uncontrolled case assumes 96 hours of downtime versus four in the managed case, with €20,000/hour in lost margin. The figures are not derived from measured probabilities.

| **Item (€m)** | **Uncontrolled** | **Managed** |
|---|---|---|
| Margin lost to downtime | 1.92 | 0.08 |
| Penalties | 0.30 | 0.00 |
| Technical recovery | 0.45 | 0.03 |
| Future margin lost to churn | 0.80 | 0.02 |
| Total | 3.47 | 0.13 |

Difference: €3.34m. Mechanisms: independent diagnosis, architectural control, rollback, substitutes and exercises. Measure B5-01/03/06, B6-04/05 and B8.

## 15. Four financial scenarios (II)

### 3 · Data exposure, penalties and reputation

At a fintech company, a change introduces a vulnerability. Detection is assumed to take 45 days versus two; containment seven days versus six hours from detection. Human and technical capability may reduce the extent and duration of a crisis without guaranteeing that penalties will be avoided.

| **Item (€m)** | **Uncontrolled** | **Managed** |
|---|---|---|
| Hypothetical penalties | 4.00 | 0.25 |
| Compensation | 2.00 | 0.10 |
| Investigation and recovery | 1.50 | 0.20 |
| Future margin lost to reputation | 5.00 | 0.50 |
| Total | 12.50 | 1.05 |

Difference: €11.45m. Legislation and the regulator determine actual penalties; monetize reputational damage only when evidence exists, without overlapping with customer churn.

### 4 · Liquidity pressure and possible insolvency

A company has €50m in revenue and €8m in accessible liquidity. A shock creates €12m in cash obligations falling due before additional financing is obtained. Potential shortfall: €4m, even if its book value remains positive.

| **Hypothetical item (€m)** | **Uncontrolled** | **Managed*** |
|---|---|---|
| Operational loss / cash | 3.00 | 0.30 |
| Penalties | 2.50 | 0.20 |
| Emergency recovery | 1.50 | 0.25 |
| Compensation | 2.00 | 0.15 |
| Legal and regulatory costs | 3.00 | 0.30 |
| Total | 12.00 | 1.20 |

* Breakdown of an alternative scenario carried over from the first document. It is an assumption, not a verified estimate; maturities and actual cash effects must be modeled. Insolvency cannot be inferred solely from total losses.

## 18. Tail risk, liquidity and sensitivity

Maximizing average benefit is not enough. For each alternative, simulate scenarios over 1-, 3- and 5-year horizons, incorporating incident frequency, duration, severity and correlations; system and demand growth; turnover, mentoring, training time, AI pricing, substitution costs, penalties, churn and financing.

### Reproducible simulation: proposed design

- 1. Set horizon, currency, discount rate and assets; document historical data and expert ranges.

- 2. Sample frequencies and magnitudes; condition duration and loss on proven capabilities. Introduce common provider, infrastructure, market and workforce factors.

- 3. Update the stock of skills and commitments each period; apply allocation rules and alternative operating modes.

- 4. Calculate losses without duplicate items, net value and time-specific cash $`C(t) = C(t-1) + \text{receipts} - \text{payments} + \text{available financing}`$.

- 5. Repeat with recorded random seeds and check convergence. Estimate E[L], VaRα, ESα, maximum cash deficit and probability of a shortfall without additional financing.

- 6. Perform sensitivity analysis, adverse scenarios and paired comparisons between strategies; review assumptions with finance and risk teams.

$`\mathrm{VaR}_\alpha`$ is the loss quantile; Expected Shortfall summarizes the severity of the tail beyond that quantile. The maximum funding gap per path is $`\max_t\big(0,\, -C(t)\big)`$. The probability of a cash shortfall is not legally equivalent to the probability of bankruptcy; insolvency depends on obligations, assets, refinancing and applicable law.

### Incremental investment and alternatives

Additional example from earlier work: €50,000 in annual controls, €35,000 in avoided maintenance, €30,000 in avoided incidents and €25,000 in avoided recovery/turnover costs. Net = €40,000; ROI = 80% if items do not overlap. Without evidence, this is only an illustrative business case. Optimal cost may be zero for low-criticality processes.
