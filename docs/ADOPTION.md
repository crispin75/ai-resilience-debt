# Differentiation, adoption and investment case

> Part of *The AI Resilience Debt Manifesto* · v0.2.1 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 25A. Differentiation from other strategies

No strategy is superior in all contexts. Compare actual configurations of capabilities, controls and dependencies rather than labels. The following matrix describes idealized models and plausible risks, not an empirical evaluation.

| **Dimension** | **Traditional / assisted** | **All-in AI without specific controls** | **ARD integrated** |
|---|---|---|---|
| Immediate productivity | Lower or variable; depends on AI use. | Potentially high. | High, with proportionate control investment. |
| Understanding and succession | Not guaranteed; knowledge may also be concentrated. | Exposure to erosion if work is delegated without practice. | Proven coverage, succession and transfer. |
| Validation and authority | Depends on existing governance. | Risk of nominal review and overload. | Effective review capacity and authority. |
| Dependency and recovery | Less AI-specific exposure. | Risk of service or capability loss. | Alternatives and tests based on BIA. |
| Economic risk | Traditional costs and risks. | Initial savings; potentially greater tail risk and restoration cost. | Value adjusted for cost and residual risk. |
| Own risks | Inefficiency, difficulty scaling. | Decapitalization, dependence, expectations. | Cost, bureaucracy, poor calibration or inefficient quotas. |

### What it adds to DevSecOps, SRE, ITIL and technical debt management

It retains their controls and objectives: security, quality, availability, maintainability and delivery. It explicitly adds the capacity to understand, regenerate and exercise the judgment of those governing the work; the counterfactual under reduced AI availability; and evaluation of losses and value over time.

It may recommend automating almost everything in a low-criticality prototype, whereas an essential service requires greater redundancy, practice and contingency capacity. The differentiator is the risk-based decision, not a larger number of controls.

## 25B. Positioning and organizational adoption

The starting point is pro-innovation. The aim is not to slow pilots or set AI against people. It is to incorporate, from the first pilot, a way to measure whether the value generated can be sustained and expanded under changing scenarios.

| **Stakeholder** | **What they obtain** |
|---|---|
| CIO / CTO | Productivity and quality now; architectural control, autonomy and evolution capacity later. |
| CFO / board | Dual-horizon business case, restoration costs, residual and tail risk; verifiable investment decisions. |
| Risk / CISO | Evidence of controls, alternatives, authority and recovery; integration with existing frameworks. |
| HR | Critical-skills planning, regeneration, readaptation and retention, without arbitrary headcount targets. |
| IT consultancy | Differentiation through expertise and evaluation; complements AI development transformation and enables assessment, implementation and monitoring services. |

### Why incorporate it now

Changing a model may be relatively reversible; recovering tacit knowledge or developing a cohort of seniors takes time. If an organization waits several years, training mechanisms may have disappeared. Preserving capabilities has real-option value: it retains future alternatives without requiring predictions about which technology will dominate. The marginal cost of integrating it from the outset is a hypothesis to measure, not a universally established advantage.

### How to avoid encroaching on existing initiatives

A development lifecycle transformation initiative implements AI, agents and tools; ARD evaluates the sustainability of its value, risks and capabilities that must remain. It can provide a complementary measurement and governance layer and enrich existing offerings. The public manifesto contains no prices or company brands and does not seek to replace other initiatives.

## 25C. Objections and responses

| **Objection** | **Testable response** |
|---|---|
| “We do not want to slow AI adoption” | Identify where to increase automation for greater value and where controls are needed. |
| “We need savings this quarter” | Measure the first pilot and agree performance and cost targets, not only future resilience. |
| “AI will improve dramatically” | Retain capabilities to adopt new generations, evaluate results and migrate. |
| “We do not need so many developers” | Size capabilities and alternatives by risk, not a fixed headcount. |
| “We already have an AI-enabled process” | Complement governance, measurement, continuity and economic analysis; reuse tools. |
| “This is more bureaucracy” | Select controls by impact; measure control cost and remove those that do not add value. |

## 25D. Multiyear investment case and decision criteria

Example retained from the initial executive proposal. Assumptions: €120,000 initial pilot, €300,000 total incremental annual cost (including resources and opportunity), recurring savings of €180,000/year, €3m conditional loss avoided from at most one annual event, three-year horizon and 8% discount rate. All figures are invented; savings are assumed independent of the event.

Net annual benefit $`= 180{,}000 + p \times 3{,}000{,}000 - 300{,}000`$.

```math
\mathrm{NPV} = -120{,}000 + \sum_{t=1}^{3} \frac{\text{annual benefit}}{1.08^{t}}
```

 Annual break-even: p = 4%. Three-year break-even including pilot: approximately 5.55%.

| **Annual probability** | **Annual net** | **Annual ROI*** | **3-year NPV** |
|---|---|---|---|
| 2% | −€60,000 | −20% | −€274,626 |
| 4% | €0 | 0% | −€120,000 |
| 5% | €30,000 | 10% | −€42,687 |
| 6% | €60,000 | 20% | €34,626 |
| 10% | €180,000 | 60% | €343,877 |

* Annual net / incremental recurring cost; NPV includes initial investment. Do not confuse with multiyear ROI or estimate p from this example.

### Governance decision

Agree criteria and evidence before the pilot. Initial examples, not guarantees: inventory of all critical components, verified coverage and substitutes, policy applied, two controlled exercises, RTO and minimum capacity, productivity and quality comparison, action plan. Previous pilot targets such as coverage 60→100%, recovery 8→4 h or autonomy 40→75% were illustrative; calibrate by client.

Investment in controls may not be justified if risks are low, costs high or more efficient alternatives exist. In critical processes, a negative average return does not exempt the organization from legal requirements or unacceptable-risk limits. The recommendation rests on value, tolerance and evidence, not selling a predetermined outcome.
