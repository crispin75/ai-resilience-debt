# Risk analysis

> Part of *The AI Resilience Debt Manifesto* · v0.1.0 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 09. Risk assessment techniques

Apply established techniques according to the question being addressed; do not duplicate the corporate risk management system [1,9,11,16,22,28].

| **Technique** | **Specific application** | **Outcome** |
|---|---|---|
| BIA | Critical processes, tolerable duration, minimum volume and quality. | Qmin, RTO, dependencies. |
| FMEA | Skill decay, concentration, lost mentoring, review saturation. | Modes, effects, severity, occurrence, detectability, actions. |
| FTA | Failure combinations, expert absence, provider loss. | Fault tree, common-cause dependencies. |
| Bow-tie | Central event: loss of effective control of a critical process. | Tested preventive and mitigating barriers. |
| STPA | Interactions, incentives, unsafe control actions and lack of feedback. | Control constraints and causal scenarios. |
| HRA | Human reliability under pressure, workload and time constraints. | Conditional probabilities/ranges, not individual judgments. |
| Open FAIR | Loss frequency and magnitude, adapted to capabilities. | Economic losses and ranges. |
| Monte Carlo | Propagation of uncertainty, correlations, tail risk and cash flows. | Distributions, sensitivity, VaR/ES. |
| Chaos Engineering | Controlled recovery and substitution exercises. | Experimental evidence and corrections. |

FMEA: do not base decisions solely on multiplying ordinal scales. FTA: do not assume independence of branches. HRA: calibrate to the work context. FAIR: adapted use, without claiming certification or that the financial indicators are FAIR requirements.

## 10. Risk register and barriers

| **Threat / cause** | **Risk** | **Controls / metrics** |
|---|---|---|
| Layoffs or senior departures | Orphaned subsystems, delays, recovery failure. | Map and substitutes; B1-01/02, B2-06/08. |
| AI resolves every routine task | Skill decay, lost tacit learning. | Stratified practice, mentoring; B2-03/09/10/11. |
| Superficial or overloaded review | Accepted errors, ungoverned decisions. | Review capacity, tests and authority; B4-05, B9-10/11. |
| Multiple agents, one foundation model | False redundancy and correlated failures. | Dependency map, verified alternatives; B5-04/05/07. |
| Demand grows due to AI promises | SLA and quality unattainable in contingency. | BIA, priorities and agreements; B4-06, B5-02/03, B6-04. |
| Routine work returns | Demotivation, turnover, readaptation cost. | Reskilling, transition management; B3, B2-04/05. |
| Speed pressure or fear of dissent | Nominal oversight and ignored alerts. | Escalation, protection and tests; B9-10/11/12. |

### Reference bow-tie model

Threats → preventive barriers (redundant coverage, practice, review, diversified dependencies) → loss of control → mitigating barriers (stop, substitution, alternative, contingency, communication) → consequences (downtime, inadequate quality, penalties, customer loss, cash pressure). Each barrier has an owner, effectiveness condition, test, frequency and alternative in case of failure.

Minimum register: ID, asset/process, scenario, cause, event, consequences, probability and magnitude with ranges, preventive/mitigating controls, evidence, residual risk, tolerance, owner, treatment and review date. A control that exists only on paper is not considered proven.

## 11. Dependency and continuity scenarios

| **Scenario** | **What is tested** | **Response** |
|---|---|---|
| Provider outage | Substitution, permissions, context and quality equivalence. | Another provider/model or conventional automation. |
| Widespread disruption | Truly sustainable human capacity and alternative modes. | Prioritize critical service and manage expectations. |
| Regulatory/contractual restriction | Processes where a given AI use is no longer permitted. | Compliant alternative workflow, data and permission controls. |
| Unacceptable cost or latency | Profitability under new conditions. | Reallocate work, models and costs; renegotiate commitments. |
| Silent quality degradation | Independent evaluation and change detection. | Fallback, stop actions and revert to validated version. |
| Loss of key people | Substitution and architectural understanding. | Substitution, transfer and retest. |
| Combined shocks | Common dependencies, expert absence and high demand. | Joint contingency and funding test. |

### Operating modes

M0 normal: AI available with routine controls. M1 alternative: another provider/model or local AI. M2 restricted: AI only for permitted tasks, conventional automation and humans. M3 degraded: prioritized minimum service, human workflow when appropriate. M4 safe suspension: when operation without intolerable risk is impossible.

The BIA defines Qmin (accepted service units per period), minimum quality, tolerable duration, RTO and, where appropriate, RPO. A tested path must exist from each plausible scenario to a mode meeting those limits. The goal is not to duplicate all normal production, but to preserve viability and priority commitments [11,33].
