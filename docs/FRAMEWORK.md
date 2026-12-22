# Framework

> Part of *The AI Resilience Debt Manifesto* · v0.2.0 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 04. The nine dimensions

| **Block** | **Risk or capability** | **Indicators** |
|---|---|---|
| B1 · Intellectual capital | Understanding, redundant knowledge, architecture and intent. | 6 |
| B2 · Skills and renewal | Autonomy, decay, reskilling, senior replacement, experiences and mentoring. | 11 |
| B3 · Motivation and human capital | Satisfaction, routine work, retention and readaptation. | 5 |
| B4 · Productivity and quality | Output, quality, delivery and review dependency. | 6 |
| B5 · Operational resilience | Recovery, degraded service, providers and validation. | 7 |
| B6 · Customers | Expectations, satisfaction, SLA, retention and reputation. | 6 |
| B7 · Competitiveness | Relative capacity, awards, market share and innovation. | 6 |
| B8 · Economic risk | Expected loss, tails, liquidity and returns. | 10 |
| B9 · Governance | Debt, allocation, risk, challenge, intervention and escalation. | 12 |
| EXP · Experimental | Independent problem framing. | 1* |

Total: 69 consolidated candidate metrics and one experimental metric. The blocks are not independent financial addends. The same causes may influence several metrics; losses are monetized only once.

### Four complementary levels

Intellectual capital: what we know. Skills capital: what we can do. Regenerative capacity: how we acquire and transfer that knowledge. Control capacity: how we exercise it in decisions. The new dimensions in B2 and B9 strengthen the last two levels in particular.

## 05. Accumulation and regeneration dynamics

AI adoption changes both the supply of capabilities and business demand. It can accelerate production, release time for learning and improve quality, or destroy opportunities for practice and increase commitments beyond alternative capacity.

| **Trajectory** | **Mechanism** | **Early signal** |
|---|---|---|
| Cognitive accumulation | The system grows faster than human understanding. | B1-05; decline in B1-01 |
| Learning erosion | Diagnosis, design and experiences that trained juniors are delegated. | B2-09/10/11 before B2-08 |
| Nominal oversight | Code volume grows while time/authority to challenge it declines. | B4-05; B9-10/11/12 |
| Productivity ratchet | Higher productivity is embedded in targets and contracts. | B4-06; B5-03 |
| Adverse transition | Resuming tasks requires reskilling and managing demotivation. | B2-04/05; B3-01/05 |
| Business impact materializes | A failure or restriction turns gaps into losses or unmet demand. | B6/B7/B8 |

### Stock-and-flow model

Let $`\mathbf{D}(t)`$ be a vector of comparable gaps relative to risk-based targets:

```math
\mathbf{D}(t+1) = \mathbf{D}(t) + \text{new gaps} + \text{worsening} - \text{verified closures} + \Delta_{\text{scope/target}}
```

with an explicit term for changes in scope or target. Each cause remains traceable. Aggregation is possible only in compatible units or by restoration cost.

At the skill level:

```math
K(t+1) = K(t) + \text{learning} + \text{transfer} + \text{recruitment} - \text{skill decay} - \text{departures}
```

 Transfer preserves organizational capability when it increases the number of people able to exercise it independently, even if it creates no new skill. The coefficients are empirical, not universal constants.

*The hypothesis is not that AI necessarily creates more defects: risk may grow because an organization takes longer to detect, contain or recover from any defect.*

## 06. Integration into existing work

ARD does not replace development lifecycles, DevSecOps, SRE, ITIL or business processes. It operates as a layer for managing capabilities, dependencies and value. Its original application is software engineering; it is also relevant to bid management, legal services, financial services, customer support and other knowledge-intensive work.

| **Stage** | **Integrated control** | **Evidence** |
|---|---|---|
| Planning | Inventory components, risks, dependencies, roles and skills. Label tasks by stratum. | BIA, coverage matrix, backlog. |
| Allocation | Choose AI-led, human-led or guided-learning mode; reserve review capacity. | Mode, owner, gap to address. |
| Design | Several seniors must be able to reason about architecture and material decisions. | ADR, alternatives, constraints, tests. |
| Construction | AI for acceleration, representative human practice to retain/regenerate capabilities. | Artifact, participation and review record. |
| Validation | Routine quality and security tests plus independent evidence where risk requires it. | Test, rubric, competent review and approval. |
| Operations | Runbooks, alternatives, substitution, stop authority and drills. | Timings, outcomes and exercise traces. |
| Review | Recalculate gaps, capacity, cost and risk. Adjust allocation and training. | Dashboard, exceptions, actions and retests. |

### What it means to understand ALL the code

Collective coverage of the entire required scope: no critical component lacks demonstrated human understanding, with redundancy proportionate to risk. This does not require each person to memorize every line. It does require several senior engineers to explain the overall architecture, cross-cutting decisions and the consequences of changes, and sufficient knowledge of modules and their interactions.

## 07. Representative task allocation

Reserving problems for humans is a learning and continuity control, not an employment quota. Avoid assigning people only the cases agents cannot resolve: practice in everyday, simple and complex tasks would be lost.

| **Problem type** | **Small** | **Medium** | **Large** |
|---|---|---|---|
| Features | 10% | 15% | 20% |
| Bugs | 15% | 20% | 25% |
| Refactoring | 10% | 20% | 25% |
| Integrations | 10% | 20% | 30% |
| Security | 20% | 30% | 40% |
| Performance | 15% | 25% | 35% |
| Architecture | 30% | 50% | 80% |

Illustrative human-led work allocations from earlier drafts. These are neither universal recommendations nor experimental results; they must be recalibrated by domain, difficulty and criticality as well as size.

### Sampling rules

Define strata $`s = \text{domain} \times \text{type} \times \text{size} \times \text{difficulty} \times \text{criticality}`$. In each window select representative real work; for rare and critical strata, use simulations. Assign according to skill needs, seniority and mentoring. Measure hours or equivalent units, not raw ticket counts. Review the distribution when technology or staff turnover changes.

Modes: AI-led (a person is accountable for the result, AI performs most work); human-led (a person frames, reasons and executes decisions, with AI assisting within limits); guided learning (a junior performs and explains work with a senior's support); independent test (the AI being evaluated is withdrawn). Record mode, scope, evidence and success criterion. Independent testing does not mean banning AI in normal work.

## 08. Learning, succession and effective authority

### Preserve the ability to develop senior professionals

The organization maintains a catalogue of experiences by role: ambiguous analysis, diagnosis, design, testing, incidents, architecture decisions and communication with users. Junior staff need to perform tasks, observe, receive feedback and demonstrate autonomy. Documentation and AI assistants complement, but do not guarantee, tacit knowledge transfer [4,13,14,25].

The succession plan includes experts and substitutes per component; junior, intermediate and senior levels defined by demonstrated competencies; time to qualification; mentoring capacity; and projected departures. Mentoring is planned work with allocated capacity and recognition.

### Do not confuse oversight with human presence

A person may understand the system but lack time, permissions, legitimacy or psychological safety to challenge decisions. Formal and effective authority, escalation mechanisms, protection against retaliation and records of risk resolution are required. Do not reward the number of objections or punish reasoned disagreement [17,26,27].

| **Capability** | **Verification** |
|---|---|
| Detect | Identify incorrect outcomes among correct and incorrect ones. |
| Challenge | Argue with evidence; distinguish errors from preferences. |
| Intervene | Stop, modify, contain or reverse before intolerable harm. |
| Escalate | Obtain an appropriate decision within the required time. |
| Learn | Update controls, distribute knowledge and retest. |

For agents capable of taking action, subsequent human intervention is not always sufficient: irreversible or high-impact actions require preventive barriers, scope and permission limits, segregation and observability; use independent technical safeguards as well as human controls.

## 17. Competitiveness, people and two time horizons

### The productivity ratchet effect

Initial improvements become embedded in targets, budgets, SLAs and board perceptions. The organization may retain competencies yet depend on AI to meet its new service level. A restriction may affect the entire market, but competitors will differ in substitution, recovery and demand-capture capacity. Include the value of opportunities during a crisis, not only avoided losses.

### Employee experience and expectations

Experimental research suggests that returning from assisted tasks to individual tasks can reduce intrinsic motivation and increase boredom [6]. It does not establish permanent organizational effects. Measure motivation, satisfaction, resumed routine work, reskilling and retention; plan workload changes and communication. Expectation theory [15] helps explain why a service still better than its initial state may be perceived as worse when expectations have risen.

### Projection of generational continuity

With 100 seniors, 10% annual departures and no replacements, $`S(t) = 100 \times 0.9^{t}`$. Approximately 35 remain after ten years. With ten qualified additions at the end of each year, the simplified model maintains 100. Training has a lag: model cohorts, progression probabilities and specialties.

| **Year** | **0** | **2** | **4** | **6** | **8** | **10** |
|---|---|---|---|---|---|---|
| No replacements | 100 | 81 | 66 | 53 | 43 | 35 |
| 10 additions/year | 100 | 100 | 100 | 100 | 100 | 100 |

In 90 days: identify higher-value automation, measure output and controls, conduct tests and obtain concrete results. In 3–5 years: innovation capacity, autonomy, recovery and talent regeneration. The differentiator is the ability to keep adapting when similar tools become accessible to everyone [8].
