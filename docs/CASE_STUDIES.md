# Case studies

> Part of *The AI Resilience Debt Manifesto* · v0.2.1 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 01. Three cases that illustrate the problem

### Knight Capital (2012): automation without adequate control

On 1 August 2012, a faulty deployment of automated trading software caused losses exceeding $460 million in approximately 45 minutes. The SEC identified deficiencies in controls and risk management [19]. Execution speed exceeded the organization's capacity to contain the situation.

### TSB Bank (2018): technological dependence and recovery

The technology migration affected all branches and a substantial proportion of its 5.2 million customers. Penalties imposed in 2022 amounted to £48.65 million, with £32.7 million in customer compensation: £81.35 million excluding other costs [20].

### USS Yorktown (1942): resilience built in advance

Following damage in the Coral Sea, its crew and the repair teams at Pearl Harbor returned the carrier to combat readiness in an exceptionally short period, commonly described as about three days. At Midway, it temporarily regained functionality despite further damage, although it ultimately sank [21]. Its recovery capacity resulted from a combination of design, preparation, skilled personnel and procedures.

| **Case** | **Lesson** |
|---|---|
| Knight Capital | Automated execution requires proportionate control and intervention capacity. |
| TSB | Outsourcing or automating execution does not remove responsibility for continuity. |
| Yorktown | The ability to operate after damage is built and tested before a crisis. |

*These cases do not constitute causal evidence of ARD: the two business incidents predate generative AI. Yorktown is an analogy for resilience, not a guarantee of survival.*

## 16. Cross-industry case: bid management office

The example extends ARD beyond software. It uses illustrative values, not data to be attributed to a particular company.

| **Indicator** | **Before** | **Normal AI** | **Without AI, capability preserved** |
|---|---|---|---|
| Bids/year | 400 | 700 | 400 |
| Volume index | 100 | 175 | 100 |
| Technical score | 27/30 | 29/30 | 27/30 |

Volume gain: +75%. Drop from the current level: (700−400)/700 = 42.86%. Even without skill decay, alternative capacity no longer meets demand of 700. If skill loss reduced output to 300, the drop would be 57.14%. The decline from 29 to 27 represents two points, or 6.90% relative, not a proportional reduction in contract awards.

### Illustrative commercial model

Assume, solely to demonstrate the mechanism, a 20% win rate with AI, 15% in fallback mode and €50,000 average margin per award. Expected awards: 140 versus 60. Incremental margin exposed: (140−60) × 50,000 = €4m/year. This is not a forecast; historical data on comparable bids, price, customer type, quality and competition are required.

| **Factor** | **How it is measured** |
|---|---|
| Volume | 700 vs 400; hourly productivity and sustainable capacity. |
| Quality | Blind rubric and error/breach rate. |
| Expectations | Response and quality commitments to consuming departments. |
| Competition | Common failure, asymmetric failure and displaced-demand scenarios. |
| Motivation | Readaptation and routine-task workload. |

*Preserving pre-AI human capabilities does not guarantee post-AI business continuity.*
