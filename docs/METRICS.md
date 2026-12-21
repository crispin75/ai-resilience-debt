# Metric catalogue

> Part of *The AI Resilience Debt Manifesto* · v0.1.0 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 19. Metric catalogue: common protocol

The following 70 specifications retain the repository identifiers. Original metric names are preserved; formulas, frequencies, sources and criteria are design proposals in this edition. References support related concepts, not the validity of each indicator or regulatory equivalence.

### Measurement rules

•  Unit of analysis: process, component, domain, team or service; versioned inventory and documented criticality.

•  Define normal/alternative modes, permitted assistance, period, resources, quality thresholds and task mix. Compare equivalent conditions; adjust for complexity differences.

•  Record numerator, denominator, unit, direction, date, source, owner, uncertainty and evidence status. A zero denominator is not applicable; missing data are unknown, not zero.

•  Use aggregate measures, intervals and sensitivity where possible. Protect employee information and avoid individual surveillance.

•  Distinguish leading indicators (mentoring, coverage, validation), state indicators (skills, dependence) and consequences (losses, churn). Not all belong in ARDI.

•  Targets and frequencies are adjusted by criticality. A critical veto is reported separately and is not offset by favorable indicators.

### Notation

w: approved criticality weight; I[condition]: 1 if satisfied, 0 otherwise; Q: quality-accepted output; H: effective hours; PV: present value; E[L]: expected loss. ↑/↓ indicate desirable direction, not universal requirements. NIST refers to frameworks [1,2,23]; links to AI Act articles are thematic and subject to scope [10].

## B1. Intellectual capital and knowledge

#### B1-01  |  Human Knowledge Coverage

**Human understanding coverage ·** 100 × Σ(wᵢ × I[verified understanding]) / Σwᵢ; %

**Evidence / frequency:** Component inventory, explanation, diagnosis and safe change; quarterly and after relevant changes.

**Interpretation:** ↑. Every critical component requires coverage; the average does not override the veto.

Antecedents: [3,5,12] coverage rather than debt narrative. Thematic traceability: GOVERN 3.1; MAP 1.2; ISO 30401; ISO 42001.

#### B1-02  |  Knowledge Redundancy

**Knowledge redundancy ·** nᵢ = people with current independent competence per component; minimum and 10th percentile.

**Evidence / frequency:** Capability map and substitution test; monthly and upon turnover.

**Interpretation:** ↑. Two or three people may be initial thresholds; do not count nominal knowledge or correlated absences.

Antecedents: [5] competence rather than authorship proxy. Thematic traceability: GOVERN 3.1; ISO 30401; ISO 22301.

#### B1-03  |  Knowledge Freshness

**Knowledge freshness ·** Days since last valid demonstration; % of evidence within the agreed window.

**Evidence / frequency:** Date, version and scope of each test; monthly.

**Interpretation:** Lower age / greater freshness. Invalidate evidence when changes alter the competence required.

Antecedents: [3,12] adds time since evidence. Thematic traceability: GOVERN 1.5; ISO 30401.


#### B1-04  |  Architectural Ownership

**Human architectural ownership ·** 100 × relevant decisions with a competent owner and verified rationale / relevant decisions.

**Evidence / frequency:** ADR, alternative review and independent interview; per decision / quarterly.

**Interpretation:** ↑. Signing an ADR is not enough; several seniors must understand the cross-cutting architecture.

Antecedents: [1,10] verifies capability, not assigned responsibility alone. Thematic traceability: GOVERN 2.1, 3.1; ISO 42001; COBIT.

#### B1-05  |  Knowledge Growth Ratio

**Knowledge growth ·** gK/gR, growth rates of demonstrated and required knowledge units; also publish both rates and coverage K/R.

**Evidence / frequency:** Versioned inventory and tests; quarterly.

**Interpretation:** If gR > 0, ≥1 suggests knowledge is keeping pace; if gR ≤ 0, report difference and coverage without ratio. Adjust for difficulty changes.

Antecedents: [3,12] longitudinal divergence; report both terms. Thematic traceability: GOVERN 1.5; ISO 30401.

#### B1-06  |  Intent Coverage

**Intent coverage ·** 100 × decisions whose rationale, constraints and alternatives are understood / material decisions.

**Evidence / frequency:** ADR, requirements, interviews and change test; per change.

**Interpretation:** ↑. Do not confuse the existence of documents with understanding intent.

Antecedents: [3] operational coverage. Thematic traceability: GOVERN 1.4; ISO 30401; ISO 42001.

## B2. Skills and generational renewal

#### B2-01  |  Autonomous Resolution Rate

**Autonomous resolution ·** 100 × representative tasks passed without the assistance being tested / valid tasks.

**Evidence / frequency:** Stratified samples, rubric and time; quarterly.

**Interpretation:** ↑. Allow agreed conventional tools; do not penalize legitimate AI use outside the test.

Antecedents: [4] recurring organizational assessment. Thematic traceability: MAP 1.2; GOVERN 3.1; AI Act art. 4 (relationship).

#### B2-02  |  Skill Coverage

**Skill coverage ·** 100 × Σ(wⱼ × I[demonstrated skill]) / Σwⱼ.

**Evidence / frequency:** Role–skill matrix and evidence; quarterly.

**Interpretation:** ↑. Cover critical combinations of role, domain and level, not just total skills.

Antecedents: [4,12] criticality and direct evidence. Thematic traceability: GOVERN 2.2, 3.1; ISO 30414; ISO 30401.

#### B2-03  |  Skill Decay Rate

**Skill decay ·** [S(t₀) − S(t₁)] / (t₁ − t₀), rubric points per quarter.

**Evidence / frequency:** Equivalent tests, same profile and adjustments for difficulty changes; quarterly.

**Interpretation:** ↓. Distinguish real loss, measurement variability and task changes; baseline essential.

Antecedents: [4] longitudinal measure. Thematic traceability: GOVERN 1.5; ISO 30414.

#### B2-04  |  Skill Recovery Time

**Skill recovery time ·** Days/hours from start of recovery until threshold is reached in a repeated test.

**Evidence / frequency:** Recovery plan, initial/final assessment; per incident or exercise.

**Interpretation:** ↓. Unrecovered cases are censored, not recorded as zero.

Antecedents: [4] recovery focus. Thematic traceability: GOVERN 2.2; ISO 30414; ISO 22301.


#### B2-05  |  Reskilling Cost

**Reskilling cost ·** Training hours × hourly cost + mentoring + materials + margin of genuinely displaced capacity, without double counting.

**Evidence / frequency:** Finance, training and time records; per plan / quarterly.

**Interpretation:** ↓ for equal achievement. Separate direct expense, opportunity cost and costs already allocated.

Antecedents: [4] monetizes capability restoration. Thematic traceability: MAP 1.4; ISO 30414; FAIR (adaptation).

#### B2-06  |  Engineering Replacement Time

**Expert replacement time ·** Days from unavailability until a substitute passes all required tests.

**Evidence / frequency:** Simulation or actual substitution; per event / semiannually.

**Interpretation:** ↓. Measure organization-specific knowledge, not merely recruitment.

Antecedents: [5] time to replace knowledge. Thematic traceability: GOVERN 3.1; ISO 30401; ISO 22301.

#### B2-07  |  Junior Progression Rate

**Junior progression ·** 100 × cohort members reaching the planned milestone / eligible people; supplement with time to milestone.

**Evidence / frequency:** Junior–mid–senior rubrics, work samples and mentoring; semiannually.

**Interpretation:** ↑. Record departures and role changes; do not equate tenure with seniority.

Antecedents: [4,13] independent demonstration. Thematic traceability: GOVERN 2.2; ISO 30414; ISO 30401.

#### B2-08  |  Seniority Replacement Ratio

**Seniority replacement ·** Newly qualified seniors (promotions + hires) / senior departures; by domain and period.

**Evidence / frequency:** HR and competence validation; rolling annual.

**Interpretation:** ≥1 if required staffing is stable; if no departures, report numerator and gap without ratio.

Antecedents: [12,13] succession exposure; zero departures reported separately. Thematic traceability: GOVERN 3.1; ISO 30414.


#### B2-09  |  Experiential Learning Coverage

**Experiential learning coverage ·** 100 × required experiences completed to criterion / required experiences, weighted by criticality.

**Evidence / frequency:** Experience catalogue: diagnosis, design, incidents, negotiation; quarterly.

**Interpretation:** ↑. Observing a task is not equivalent to doing it; distinguish opportunities from skills already acquired.

Antecedents: [13] tracks learning pathways lost to automation. Thematic traceability: GOVERN 2.2; ISO 30401; ISO 30414.

#### B2-10  |  Human Mentoring Exposure

**Human mentoring exposure ·** Hours of active real work with qualified mentor / target hours; distribution by domain.

**Evidence / frequency:** Pairing, shadowing and debrief sessions; monthly.

**Interpretation:** ↑ up to target. Do not count administrative meetings or AI mentoring as human mentoring.

Antecedents: [13] exposure rather than nominal mentoring. Thematic traceability: GOVERN 2.2; ISO 30401.

#### B2-11  |  Knowledge Transfer Capacity

**Knowledge transfer capacity ·** 100 × transfers resulting in verified recipient autonomy / planned transfers due.

**Evidence / frequency:** Teach-back test and subsequent execution; quarterly.

**Interpretation:** ↑. Include pending and failed transfers; do not use document count as an outcome.

Antecedents: [12,14] effectiveness rather than documentation count. Thematic traceability: GOVERN 3.1; ISO 30401.

## B3. Motivation and human capital

#### B3-01  |  Motivation Gap

**Motivation gap ·** Mean intrinsic motivation score with AI − mean in alternative mode, on agreed scale.

**Evidence / frequency:** Brief paired anonymous survey; per exercise / semiannually.

**Interpretation:** ↓ in adverse magnitude. Do not infer causation from a single survey; control novelty, workload and order.

Antecedents: [6] organizational transition assessment. Thematic traceability: SPACE; ISO 30414; NIST MAP 1.6.

#### B3-02  |  Satisfaction Gap

**Satisfaction gap ·** Difference in job satisfaction between modes, in points on a stable scale.

**Evidence / frequency:** Aggregated paired surveys and interviews; per transition.

**Interpretation:** ↓ in adverse magnitude. Do not confuse intrinsic motivation with general satisfaction.

Antecedents: [6,7] contingency-specific. Thematic traceability: SPACE; ISO 30414.

#### B3-03  |  Routine Work Exposure

**Resumed routine work exposure ·** 100 × fallback hours on previously automated routine tasks / total fallback hours.

**Evidence / frequency:** Task taxonomy, observation and workload; per exercise.

**Interpretation:** Contextual. Not all routine work is harmful; relate it to capability, safety and acceptable workload.

Antecedents: [6] practical transition load. Thematic traceability: ISO 30414; SPACE.

#### B3-04  |  Employee Retention at Risk

**Employee retention at risk ·** Σ[P(departure given transition) − P(departure given baseline)] across cohort; expected people.

**Evidence / frequency:** Aggregate cohort model, retention data and scenarios; semiannually.

**Interpretation:** ↓. Do not use to predict or penalize individuals; uncertain estimate, not additive with turnover costs already modeled.

Antecedents: [6,7] scenario attribution requires validation. Thematic traceability: ISO 30414; COSO ERM.

#### B3-05  |  Human Readaptation Time

**Human readaptation time ·** Time until both technical threshold and sustainable employee-experience threshold are met.

**Evidence / frequency:** Performance tests and aggregate survey; per transition.

**Interpretation:** ↓. Require stability throughout agreed window; distinguish from purely technical recovery.

Antecedents: [4,6] joint recovery. Thematic traceability: ISO 22301; ISO 30414; SPACE.

## B4. Productivity and quality

#### B4-01  |  AI Productivity Gain

**AI productivity gain ·** 100 × (Q_AI/H_AI − Q_base/H_base)/(Q_base/H_base), Q = accepted output.

**Evidence / frequency:** Comparable output units, total hours including review and rework; monthly.

**Interpretation:** ↑. Hold quality and task mix constant; include token and tooling costs separately.

Antecedents: [7,8] established outcome, contextual baseline. Thematic traceability: DORA Metrics; SPACE; MAP 1.4.

#### B4-02  |  AI Productivity Dependency

**Productivity dependency ·** 100 × (Q_normal − Q_alt)/Q_normal for equal period and resources.

**Evidence / frequency:** Alternative-mode exercise, accepted output; quarterly.

**Interpretation:** Contextual. Dependence is not debt if alternative mode meets tolerance.

Antecedents: [8] counterfactual dependence. Thematic traceability: ISO 22301; DORA Metrics.

#### B4-03  |  Quality Dependency Index

**Quality dependency ·** q_normal − q_alt on predefined scale; also report relative gap if denominator valid.

**Evidence / frequency:** Blind evaluation, defects or scores, distributions; per exercise.

**Interpretation:** ↓ adverse gap. Do not aggregate heterogeneous scores; keep minimum quality as a veto.

Antecedents: [7,8] dependence not absolute quality. Thematic traceability: ISO/IEC 25010; ISO 9001; NIST MEASURE 1.


#### B4-04  |  Delivery Time Dependency

**Delivery time dependency ·** T_alt/T_normal and difference in hours/days; median and p90.

**Evidence / frequency:** Delivery traces and service classes; monthly / per exercise.

**Interpretation:** ↓. Distinguish lead time from working time and queues.

Antecedents: [8] scenario-conditioned. Thematic traceability: DORA Metrics; ITIL; ISO 22301.

#### B4-05  |  Human Validation Gap

**Human validation gap ·** Required hours of competent review − effective available hours per period.

**Evidence / frequency:** Backlog, criticality and actual review time; weekly.

**Interpretation:** ≤0 desirable. Another agent does not replace independent validation where required.

Antecedents: [1,10] supervision throughput. Thematic traceability: GOVERN 3.1; AI Act art. 14 (where applicable).

#### B4-06  |  Productivity Ratchet Index

**Productivity ratchet index ·** Committed demand / sustainable capacity of alternative mode, for equal period and quality.

**Evidence / frequency:** Budget, pipeline, SLA and BIA; monthly.

**Interpretation:** >1 indicates a volume gap, not necessarily a breach if viable prioritization exists.

Antecedents: [8,11] commitment–capacity mismatch. Thematic traceability: MAP 1.1; ISO 22301; ITIL.

## B5. Operational and technological resilience

#### B5-01  |  Human Recovery Time

**Human control recovery time ·** Hours from defined event until diagnosis, authority and effective control are restored.

**Evidence / frequency:** Exercise and time log; quarterly for critical assets.

**Interpretation:** ↓ and ≤ tolerance. Not necessarily equivalent to the service RTO.

Antecedents: [1,11] human capability recovery. Thematic traceability: ISO 22301; SP 800-34; NIST MANAGE.

#### B5-02  |  Minimum Viable Business Capacity

**Minimum viable capacity ·** Q_min in accepted units per period, q_min and tolerable duration; threshold set by BIA.

**Evidence / frequency:** Map of obligations and dependencies, finance; annually / relevant change.

**Interpretation:** Do not optimize blindly: this is a design requirement; validate prioritization and legal limits.

Antecedents: [11] AI-contingency application. Thematic traceability: ISO 22301; SP 800-34; EU DORA.

#### B5-03  |  Degraded Mode Capacity

**Degraded-mode capacity ·** 100 × sustainable Q_alt at q_min / Q_normal; verify Q_alt ≥ Q_min.

**Evidence / frequency:** Load and quality tests over agreed duration; semiannually.

**Interpretation:** ↑ up to threshold. Distinguish peak from sustainable capacity and AI/non-AI alternatives.

Antecedents: [11] demonstrated mode capacity. Thematic traceability: ISO 22301; EU DORA; NIS2.

#### B5-04  |  AI Provider Concentration

**AI provider concentration ·** HHI = Σsᵢ² of criticality-weighted exposure; also common-cause groups.

**Evidence / frequency:** Map of providers, foundation models, regions, identity, data and infrastructure; quarterly.

**Interpretation:** ↓ all else equal; HHI alone does not capture shared dependencies or substitutability.

Antecedents: [1,10] correlated dependency map. Thematic traceability: NIST MAP 4; ISO 42001; EU DORA.


#### B5-05  |  AI Substitution Time

**AI substitution time ·** Time to restore minimum service using a validated alternative, including data, permissions and quality.

**Evidence / frequency:** Model/provider switching exercise; semiannually.

**Interpretation:** ↓ and ≤ applicable RTO. An alternative contract is not demonstrated substitution.

Antecedents: [1,11] verified substitutability. Thematic traceability: ISO 22301; EU DORA; NIST MANAGE.

#### B5-06  |  Human Resilience Test Pass Rate

**Human resilience test pass rate ·** 100 × valid exercises passed / valid exercises executed; report plan coverage separately.

**Evidence / frequency:** Protocols, evidence, incidents and retests; quarterly.

**Interpretation:** ↑. Do not offset a critical failure with numerous easy successes.

Antecedents: [11] human capability testing. Thematic traceability: NIST MEASURE 1; ISO 22301; EU DORA.

#### B5-07  |  Independent Validation Coverage

**Independent validation ·** 100 × critical outputs verifiable by a demonstrated independent mechanism / required critical outputs.

**Evidence / frequency:** Tests, oracles, expert review and dependencies; per change / monthly.

**Interpretation:** ↑. Independence does not always require humans; avoid common model/data errors.

Antecedents: [1,10] effective independence. Thematic traceability: NIST MEASURE; AI Act art. 14; ISO 25010.

## B6. Internal and external customers

#### B6-01  |  Customer Expectation Gap

**Expectation gap ·** Expected − deliverable vector in alternative mode: volume, quality, time, reliability.

**Evidence / frequency:** SLA, interviews, surveys, documented expectations; quarterly.

**Interpretation:** ↓ adverse gap. Normalize direction of each variable; do not add incompatible units.

Antecedents: [15] contingency expectation disconfirmation. Thematic traceability: ISO 9001; ITIL; NIST MAP 1.1.

#### B6-02  |  Internal Satisfaction at Risk

**Internal satisfaction at risk ·** Expected internal ΔCSAT under scenario versus normal; interval and affected volume.

**Evidence / frequency:** Surveys of consuming departments and service models; per exercise.

**Interpretation:** ↓. Distinguish board, user and business-owner perceptions.

Antecedents: [15] internal consumers. Thematic traceability: ISO 9001; ITIL.

#### B6-03  |  External Satisfaction at Risk

**External satisfaction at risk ·** ΔCSAT/NPS or other predefined measure, with explicit scenario and horizon.

**Evidence / frequency:** Surveys, customer experience and service tests; quarterly.

**Interpretation:** ↓. NPS and CSAT are not equivalent; do not infer churn directly.

Antecedents: [15] AI dependence. Thematic traceability: ISO 9001; ITIL; NIST MAP 1.1.


#### B6-04  |  SLA Breach Probability

**SLA breach probability ·** P(lead time > deadline or quality < minimum or another contractual condition breached) under scenario.

**Evidence / frequency:** SLA, queues, load data and simulation; monthly.

**Interpretation:** ↓. Model multiple breaches and penalties according to contract.

Antecedents: [11] AI-specific stress conditions. Thematic traceability: ITIL; ISO 22301; EU DORA.

#### B6-05  |  Customer Retention at Risk

**Customer retention at risk ·** Σ[P(churn given scenario) − P(churn given normal)] across exposed customers.

**Evidence / frequency:** Calibrated churn models, cohorts and contracts; quarterly.

**Interpretation:** ↓. Adjust for common causes and avoid counting the same margin under reputation.

Antecedents: [15] requires empirical churn model. Thematic traceability: ISO 9001; FAIR (adaptation).

#### B6-06  |  Reputational Damage at Risk

**Reputational damage at risk ·** Distribution of incremental impact on trust or margin, with explicit horizon.

**Evidence / frequency:** Complaints, surveys, scenarios and market data; per scenario.

**Interpretation:** ↓. Retain nonmonetized impact if no reliable estimate exists; do not duplicate churn.

Antecedents: [16] avoid overlap with churn and revenue. Thematic traceability: COSO ERM; FAIR (adaptation).

## B7. Competitiveness and market position

#### B7-01  |  Competitive Capacity Gap

**Competitive capacity gap ·** Own Q_alt − comparable competitor Q_alt, adjusted for quality and segment.

**Evidence / frequency:** Benchmarks, public evidence and scenarios; quarterly.

**Interpretation:** Contextual. Compare common and asymmetric shocks; give explicit range if data unavailable.

Antecedents: [8,16] comparative resilience. Thematic traceability: COBIT; DORA Metrics; COSO ERM.

#### B7-02  |  Win Rate Dependency

**Win rate dependency ·** p_win normal − p_win alternative, adjusted for mix, price and competition.

**Evidence / frequency:** Comparable bid history or retrospective experiments; quarterly.

**Interpretation:** ↓ adverse gap. Do not mechanically convert technical scores into probabilities.

Antecedents: [16] calibrated commercial dependence. Thematic traceability: COSO ERM; FAIR (adaptation).

#### B7-03  |  Market Share at Risk

**Market share at risk ·** Expected Δ market share in percentage points under scenario versus baseline.

**Evidence / frequency:** Demand, competitor and capacity model; semiannually.

**Interpretation:** ↓. Do not equate own volume decline with lost market share.

Antecedents: [16] dynamic competitive effects. Thematic traceability: COSO ERM; COBIT.


#### B7-04  |  Competitive Recovery Time

**Competitive recovery time ·** Days/months to restore defined margin, share or win-rate threshold.

**Evidence / frequency:** Commercial and capacity trends; per scenario.

**Interpretation:** ↓. May exceed operational recovery; declare moving baseline.

Antecedents: [11] market recovery extension. Thematic traceability: ISO 22301; COSO ERM.

#### B7-05  |  Crisis Opportunity Value

**Crisis opportunity value ·** Σ incremental margin of capturable demand − additional acquisition/service costs.

**Evidence / frequency:** Displaced-demand, capacity and constraint scenarios; semiannually.

**Interpretation:** ↑ potential, with risk. Only demand that can actually be served; avoid duplicating savings and opportunity.

Antecedents: [16] include upside and capacity constraints. Thematic traceability: COSO ERM; real options; FAIR (adaptation).

#### B7-06  |  Innovation Capacity

**Innovation capacity ·** Validated experiments per period and time to adopt a material change, with value criteria.

**Evidence / frequency:** Hypothesis backlog, tests and outcomes; quarterly.

**Interpretation:** ↑ useful experiments / ↓ time; do not reward empty volume or confuse with routine output.

Antecedents: [8] autonomy and adaptability context. Thematic traceability: DORA Metrics; COBIT; ISO/IEC 38507.

## B8. Economic and financial risk

#### B8-01  |  Revenue at Risk

**Revenue at risk ·** Σ revenue exposed under scenario; distinguish gross amount and expected reduction.

**Evidence / frequency:** Contracts, pipeline and billing; per scenario.

**Interpretation:** ↓ net exposure. Revenue at risk is not accounting loss or margin.

Antecedents: [16] AI dependency exposure. Thematic traceability: COSO ERM; FAIR (adaptation).

#### B8-02  |  Margin at Risk

**Margin at risk ·** Baseline contribution margin − scenario margin, by horizon.

**Evidence / frequency:** Volume, award, avoidable and variable cost model; per scenario.

**Interpretation:** ↓. Distinguish margin from sales; control double counting with churn.

Antecedents: [16] economic consequence. Thematic traceability: FAIR (adaptation); COSO ERM.

#### B8-03  |  Annual Expected Loss

**Annual expected loss ·** E[L_year]; for independent additive events, Σ λⱼ × E[Mⱼ].

**Evidence / frequency:** Calibrated frequencies and magnitudes, uncertainty; quarterly.

**Interpretation:** ↓. Model dependent events jointly; do not invent frequencies.

Antecedents: [16] ARD scenario application. Thematic traceability: Open FAIR; ISO 31000.

#### B8-04  |  AI Resilience Debt at Risk

**AI resilience debt at risk ·** E[L_without adequate controls − L_with adequate controls] or distribution by scenario.

**Evidence / frequency:** Paired counterfactual, causal map and costs; quarterly.

**Interpretation:** ↓. Separate incidents unrelated to AI from amplification by an ARD deficit.

Antecedents: [16] attribution and counterfactual. Thematic traceability: Open FAIR; NIST MANAGE; ISO 23894.

#### B8-05  |  Value at Risk

**Value at Risk ·** VaR_α(L) = α quantile of losses for declared horizon.

**Evidence / frequency:** Loss distribution, Monte Carlo and validation; quarterly.

**Interpretation:** ↓. Does not indicate magnitude beyond quantile; report ES alongside.

Antecedents: [16] tail distribution application. Thematic traceability: Financial risk management; COSO ERM; not a FAIR requirement.


#### B8-06  |  Expected Shortfall

**Expected Shortfall ·** Mean of the worst 1−α tail of distribution; quantile integral if discontinuities exist.

**Evidence / frequency:** Simulation and sensitivity tests; quarterly.

**Interpretation:** ↓. Report tail and dependence assumptions, with sufficient samples.

Antecedents: [16] tail severity. Thematic traceability: Financial risk management; COSO ERM.

#### B8-07  |  Liquidity at Risk

**Liquidity at risk ·** Distribution of F = max_t(0, −available cash(t)) and its quantile; €.

**Evidence / frequency:** Dated cash flows, genuinely available financing and obligations; quarterly.

**Interpretation:** ↓. Do not confuse with VaR of accounting losses.

Antecedents: [16] cash-flow timing matters. Thematic traceability: COSO ERM; stress testing.

#### B8-08  |  Probability of Ruin

**Probability of ruin ·** P(F > 0 without viable additional financing) over declared horizon.

**Evidence / frequency:** Cash simulation, credit, covenants and shocks; quarterly.

**Interpretation:** ↓. Proxy for financing pressure, not a legal declaration of insolvency.

Antecedents: [16] explicit liquidity model. Thematic traceability: COSO ERM; stress testing.

#### B8-09  |  Resilience ROI

**Resilience ROI ·** (PV avoided losses + PV incremental opportunity − PV incremental control costs)/PV control costs.

**Evidence / frequency:** Alternative comparison, horizon and discounting; per decision.

**Interpretation:** ↑, subject to tolerable risk. Avoid counting capacity and avoided losses twice.

Antecedents: [16] avoided loss and opportunity value. Thematic traceability: ISO 31000; COBIT; cost-benefit analysis.

#### B8-10  |  Resilience-adjusted ROI

**Resilience-adjusted ROI ·** (PV AI benefits − PV AI/control costs − PV residual losses)/PV defined investment/costs.

**Evidence / frequency:** Business case with comparable scenarios; quarterly.

**Interpretation:** ↑ subject to vetoes and tail risk; declare treatment of opportunity and cost basis.

Antecedents: [16] comparable alternatives. Thematic traceability: NIST MANAGE 2; COSO ERM; COBIT.

## B9. Debt, oversight and governance

#### B9-01  |  AI Resilience Debt Index (ARDI)

**ARDI index ·** 100 × weighted mean of eligible normalized gaps, only after calibration; vector and vetoes separately.

**Evidence / frequency:** Metric, target and version register; quarterly.

**Interpretation:** ↓. Do not treat values or weights as standards; show data coverage and confidence.

Antecedents: [1,3,10] multidimensional construct; unvalidated. Thematic traceability: NIST MEASURE 1; ISO 42001; original proposal.

#### B9-02  |  AI Resilience Debt Principal

**ARD principal ·** Minimum feasible incremental cost of closing gaps to targets, in euros at date t.

**Evidence / frequency:** Remediation plans, resources and opportunities; quarterly.

**Interpretation:** ↓ if gaps genuinely close; do not sum shared controls repeatedly.

Antecedents: [3,16] restoration beyond code. Thematic traceability: ISO 23894; FAIR (adaptation); technical debt analogy.

#### B9-03  |  AI Resilience Debt Interest

**ARD interest ·** Incremental recurring cost attributable to persistent gaps per period, excluding principal.

**Evidence / frequency:** Rework, additional reviews, lost capacity and operating costs; quarterly.

**Interpretation:** ↓. Do not duplicate losses already included in E[L]; distinguish actual from expected losses.

Antecedents: [3,16] business and capability costs. Thematic traceability: ISO 23894; FAIR (adaptation).

#### B9-04  |  AI Resilience Debt Accumulation Rate

**ARD accumulation ·** Σ new gaps + worsening of existing gaps during period, in comparable units or euros.

**Evidence / frequency:** Versioned gap register and scope changes; monthly.

**Interpretation:** ↓. Separate deterioration, new assets and target changes; do not sum heterogeneous scales.

Antecedents: [3] longitudinal stock-flow view. Thematic traceability: GOVERN 1.5; ISO 42001; original proposal.


#### B9-05  |  AI Resilience Debt Repayment Rate

**ARD repayment ·** Σ verified reduction in existing gaps during period, in same unit as accumulation.

**Evidence / frequency:** Closure with evidence and retest; monthly.

**Interpretation:** ↑ if efficient. Do not confuse administrative closure with recovered capability.

Antecedents: [3] evidence-based closure. Thematic traceability: NIST MANAGE; ISO 42001; original proposal.

#### B9-06  |  Human Task Allocation Ratio

**Human-led work ratio ·** Human-led hours or equivalent units / total, by stratum; declare unit.

**Evidence / frequency:** Backlog and work-mode records; weekly.

**Interpretation:** Contextual optimum. Do not use raw ticket counts or impose universal quotas.

Antecedents: [4,10] risk-driven assignment. Thematic traceability: GOVERN 3.1; ISO 23894; original proposal.

#### B9-07  |  Stratified Task Coverage

**Stratified task coverage ·** 100 × Σ(w_s × I[sufficient human practice in s]) / Σw_s.

**Evidence / frequency:** Domain, type, size, difficulty and criticality taxonomy; monthly.

**Interpretation:** ↑. Require coverage of critical strata; do not restrict learning to small tasks.

Antecedents: [4,13] coverage of size, type, difficulty and domain. Thematic traceability: ISO 30401; ISO 30414; original proposal.

#### B9-08  |  Residual Risk Exposure

**Residual risk exposure ·** Vector of probabilities and consequences after controls, plus tolerances; € if quantifiable.

**Evidence / frequency:** Risk register and barrier tests; quarterly.

**Interpretation:** ↓ to tolerance. Formal acceptance and review date for exceptions.

Antecedents: [1,16] applied to capability erosion. Thematic traceability: ISO 31000; ISO 23894; FAIR; NIST MANAGE.


#### B9-09  |  Optimal Automation Ratio

**Optimal automation ratio ·** x* = argmax discounted expected value, subject to constraints; report by stratum.

**Evidence / frequency:** Calibrated model, scenarios, capacity and tests; quarterly.

**Interpretation:** Not a directly observed KPI. If data are unavailable, use rules and ranges, not false precision.

Antecedents: [1,16] optimization target, not directly observed KPI. Thematic traceability: NIST MANAGE 2; ISO 23894; original proposal.

#### B9-10  |  Human Challenge Effectiveness

**Human challenge effectiveness ·** TP/(TP+FN) for seeded incorrect recommendations; FP/(FP+TN) separately.

**Evidence / frequency:** Blind exercises with correct and incorrect cases and rationale; quarterly.

**Interpretation:** ↑ sensitivity and ↓ false alarms according to impact. Counting objections does not measure effectiveness.

Antecedents: [10,17] actual behavior rather than nominal oversight. Thematic traceability: GOVERN 4; MEASURE 3.3; AI Act art. 14.

#### B9-11  |  Human Override Authority

**Human override authority ·** 100 × critical scenarios with correct and timely intervention / scenarios requiring it.

**Evidence / frequency:** Stop, reversal or containment test, permissions and timing; quarterly.

**Interpretation:** ↑. Formal authority without actual permission or time does not count; irreversible actions require preventive barriers.

Antecedents: [10] exercised authority. Thematic traceability: GOVERN 3.2; AI Act art. 14; NIST MANAGE.

#### B9-12  |  Risk Escalation Effectiveness

**Risk escalation effectiveness ·** 100 × justified alerts with appropriate response within deadline / valid justified alerts.

**Evidence / frequency:** Escalation, decision and follow-up exercises; quarterly.

**Interpretation:** ↑. Response may be justified acceptance, not necessarily veto; protect the person raising the alert.

Antecedents: [17] organizational response. Thematic traceability: GOVERN 2.1, 4; ISO 42001; IIA.

## EXP. Cognitive autonomy: experimental candidate

#### EXP-01  |  Independent Problem Framing Capability

**Independent problem framing ·** Blind 0–100 score for identification, scope, hypotheses, constraints and success criteria, without AI under test.

**Evidence / frequency:** Ambiguous cases, two assessors, rubric and paired comparisons; research.

**Interpretation:** Experimental. Test reliability and additional explanatory power beyond B2-01; exclude from index.

Antecedents: [4,18] separates framing from solving; incremental validity untested. Thematic traceability: Schön; Lee et al.; GOVERN 4 (relationship).

### Specific research plan

Use ill-defined problems with incomplete information and conflicting constraints. Two blinded assessors score identification, scope, hypotheses, constraints and success (0–4 each, converted to a 100-point scale). Compare results with B2-01, experience level and quality of the assisted outcome. Measure inter-rater agreement, temporal stability and incremental explanatory power. Do not include in ARDI until differential usefulness is demonstrated.
