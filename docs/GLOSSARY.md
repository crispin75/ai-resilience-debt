> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · **Glossary**
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Glossary

**In short:** the terms and abbreviations used in this repository, in plain words.

<details>
<summary><b>On this page</b></summary>

- [The main ideas](#the-main-ideas)
- [People and learning](#people-and-learning)
- [Continuity and technology](#continuity-and-technology)
- [Money and risk](#money-and-risk)
- [Measuring](#measuring)

</details>

## The main ideas

| Term | What it means |
|---|---|
| **AI Resilience Debt (ARD)** | The gap between what you would need to stay in control of your AI-supported work and what you really have. See [the manifesto](MANIFESTO.md#what-ai-resilience-debt-means). |
| **ARDI** | *AI Resilience Debt Index*. A figure that summarizes several gaps. Lower is better. See [the ARDI index](INDEX_CALIBRATION.md). |
| **Capability** | Something your people or organization can really do. |
| **Alternative mode** | How you would work without your usual AI. It may use another AI, conventional software or people. |
| **Reduced (or degraded) mode** | Covering only the essentials while a problem lasts. |
| **Gap** | The difference between where you are and where you need to be. |
| **Principal** | What it would cost to close your gaps today. |
| **Interest** | What the gaps cost you while they remain open. |
| **Productivity ratchet** | When the extra speed from AI becomes the new minimum everyone expects. See [the framework](FRAMEWORK.md#the-productivity-ratchet). |
| **Critical veto** | A problem so serious that good results elsewhere cannot make up for it. |
| **Residual risk** | The risk that remains after you have applied your protections. |
| **Risk tolerance** | How much risk you have decided to accept. |

## People and learning

| Term | What it means |
|---|---|
| **Tacit knowledge** | What an expert knows but finds hard to put into words. |
| **Redundancy** | Having more than one person, or more than one way, to do something important. |
| **Shadowing** | Learning by accompanying someone while they work. |
| **Teach-back** | Checking that someone has understood by asking them to explain it. |
| **Psychological safety** | Being able to ask, disagree or admit a mistake without fear. |
| **Escalate** | Taking a problem to someone with the authority to decide. |
| **Override** | Stopping or changing what an automated system has decided. |

## Continuity and technology

| Term | What it means |
|---|---|
| **ADR** | *Architecture decision record*. A short note explaining a technical decision and its reasons. |
| **BIA** | *Business impact analysis*. A study of what would happen if a process stopped. |
| **Model** | The trained system behind an AI tool. Several tools may use the same one. |
| **$`Q_{\min}`$ and $`q_{\min}`$** | The minimum volume (capital Q) and the minimum quality (small q) that you can accept. |
| **RPO** | *Recovery point objective*. How much recent data you can afford to lose. |
| **RTO** | *Recovery time objective*. The time within which a service must be back. |
| **SLA** | *Service level agreement*. What you have promised a customer about the service. |
| **DevSecOps, SRE, ITIL** | Well-known ways of developing software securely, keeping systems reliable and managing IT services. |

## Money and risk

| Term | What it means |
|---|---|
| **Contribution margin** | What is left from sales after paying the costs that vary with them. |
| **Churn** | Customers who leave. |
| **Expected loss** | What you would lose in an average year. |
| **Expected Shortfall (ES)** | The average loss in the worst cases. |
| **Value at Risk (VaR)** | A loss that is not exceeded in most cases, for example in 95 out of 100. |
| **Tail risk** | Very serious outcomes that rarely happen. |
| **Monte Carlo** | Simulating many possible futures to see the range of results. |
| **Discount rate** | How much less we value future money compared with money today. |
| **NPV** | *Net present value*. What an investment brings over several years, expressed in today's money. |
| **PV** | *Present value*. What a future amount is worth today. |
| **ROI** | *Return on investment*. What you gain compared with what you spend. |

## Measuring

| Term | What it means |
|---|---|
| **Baseline** | The starting point you compare with. |
| **Calibrate** | Check that a measurement reflects reality, and adjust it if not. |
| **CSAT and NPS** | Two ways of asking customers for their opinion: how satisfied they are, and whether they would recommend you. |
| **HHI** | *Herfindahl–Hirschman index*. It measures how concentrated something is, for example in a few suppliers. |
| **Median and p90** | The middle value, and the value that nine out of ten cases do not exceed. |
| **Weight** | How much something counts in a calculation. |

The techniques FMEA, FTA, bow-tie, STPA, HRA, Open FAIR and chaos engineering are explained in the [risk analysis](RISK_ANALYSIS.md#which-technique-for-which-question).

---

← Previous: [Framework](FRAMEWORK.md) &nbsp;|&nbsp; [Back to top](#glossary) &nbsp;|&nbsp; Next: [Risk analysis](RISK_ANALYSIS.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
