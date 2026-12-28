> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** **Risk analysis** · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Risk analysis

**In short:** this page helps you answer three questions. What could go wrong? What is protecting us? And how would we keep working if it happened anyway? You do not need to be a risk specialist to follow it.

<details>
<summary><b>On this page</b></summary>

- [Start with four simple questions](#start-with-four-simple-questions)
- [Common ways things go wrong](#common-ways-things-go-wrong)
- [Keeping a risk register](#keeping-a-risk-register)
- [What if AI were not available?](#what-if-ai-were-not-available)
- [Which technique for which question](#which-technique-for-which-question)

</details>

## Start with four simple questions

Before choosing any technique, take one important process and ask:

1. **What could go wrong** if AI failed, made mistakes or could no longer be used?
2. **How would we notice,** and how soon?
3. **What would we do** in the meantime?
4. **How bad could it get** before we recovered?

If you can answer these with confidence and evidence, you are in good shape. If the answers are vague, you have found where to start.

## Common ways things go wrong

These seven situations are typical. For each one we suggest what may help, and which metrics show whether it is working.

| What happens | What it can lead to | What helps | How to track it |
|---|---|---|---|
| **Experts leave or are laid off** | Parts of the system nobody understands, delays, failed recoveries. | Know who knows what, and prepare substitutes. | [B1-01](metrics/B1.md#b1-01), [B1-02](metrics/B1.md#b1-02), [B2-06](metrics/B2.md#b2-06), [B2-08](metrics/B2.md#b2-08) |
| **AI does all the routine work** | People lose skills, and beginners never gain them. | Keep a varied sample of real work for people, plus mentoring. | [B2-03](metrics/B2.md#b2-03), [B2-09](metrics/B2.md#b2-09), [B2-10](metrics/B2.md#b2-10), [B2-11](metrics/B2.md#b2-11) |
| **Reviews are rushed or superficial** | Mistakes get approved, and decisions escape control. | Protect time for review, and test whether it catches errors. | [B4-05](metrics/B4.md#b4-05), [B9-10](metrics/B9.md#b9-10), [B9-11](metrics/B9.md#b9-11) |
| **Several AI tools share the same underlying model** | They look like a backup for each other, but can all fail at once. | Find out what your tools have in common, and test real alternatives. | [B5-04](metrics/B5.md#b5-04), [B5-05](metrics/B5.md#b5-05), [B5-07](metrics/B5.md#b5-07) |
| **Demand grows because AI is so fast** | Promises you cannot keep when AI is unavailable. | Agree priorities in advance, and be careful with commitments. | [B4-06](metrics/B4.md#b4-06), [B5-02](metrics/B5.md#b5-02), [B5-03](metrics/B5.md#b5-03), [B6-04](metrics/B6.md#b6-04) |
| **Routine tasks return to people** | Frustration, resignations, a costly period of adjustment. | Retraining and good management of the change. | [B2-04](metrics/B2.md#b2-04), [B2-05](metrics/B2.md#b2-05) and [block B3](metrics/B3.md) |
| **People feel rushed or afraid to disagree** | Oversight on paper only, warnings ignored. | A clear way to raise concerns, protection and practice. | [B9-10](metrics/B9.md#b9-10), [B9-11](metrics/B9.md#b9-11), [B9-12](metrics/B9.md#b9-12) |

## Keeping a risk register

A risk register is a list of what worries you and what you are doing about it. A spreadsheet is enough. For each risk, note:

- **What it is:** an identifier, the process affected, the situation, its cause and its possible consequences.
- **How likely and how serious it is.** Use ranges ("between two and six days") rather than an exact figure that you cannot support.
- **What protects you:** what helps prevent it, and what would limit the damage.
- **The evidence** that those protections work.
- **What risk remains,** and whether it is acceptable.
- **Who is responsible,** what happens next, and when you will look at it again.

> **A golden rule:** a protection that exists only on paper does not count as proven.

### Drawing it: the bow-tie

A useful drawing looks like a bow tie. In the middle is the event you fear most, here *losing effective control of a critical process*. On the left is everything that could cause it. On the right is everything that could follow. Protections sit on both sides.

```mermaid
flowchart LR
  A["What could cause it<br/>experts leave, AI fails,<br/>reviews are rushed"] --> B["Protections that PREVENT it<br/>shared knowledge, practice,<br/>real review, varied suppliers"]
  B --> C(("We lose<br/>control"))
  C --> D["Protections that LIMIT it<br/>stop the system, switch,<br/>plan B, tell people"]
  D --> E["What could follow<br/>outage, poor quality, fines,<br/>lost customers, cash problems"]
```

For every protection, ask: who looks after it? Under what conditions does it work? How and how often is it tested? And what if the protection itself fails?

## What if AI were not available?

"The AI stops working" is only one of several possibilities. Each tests something different.

| Situation | What you find out | A possible response |
|---|---|---|
| **Your provider has an outage** | Whether you can really switch, with the right permissions, information and quality. | Use another provider or model, or conventional software. |
| **There is a widespread failure** | How much people could truly sustain by themselves. | Protect essential services and tell customers what to expect. |
| **A law or contract restricts its use** | Which processes would no longer be allowed. | A compliant way of working, with proper control of data and permissions. |
| **It becomes too expensive or too slow** | Whether the process still makes economic sense. | Redistribute the work, change models, renegotiate commitments. |
| **Quality gets worse without warning** | Whether you would notice. | Independent checks, stopping automatic actions, returning to a version you trust. |
| **Key people leave** | Whether someone else really understands the system. | Bring in the substitute, transfer the knowledge, test again. |
| **Several of these at once** | Whether your plans depend on the same people or resources. | A joint exercise that also covers money. |

The fifth is easy to overlook. An outage is obvious, but a gradual drop in quality can go unnoticed for months.

### Five gears

Instead of thinking only "working" or "not working", define intermediate levels:

| Mode | What it means |
|---|---|
| **M0 · Normal** | AI is available, with the usual checks. |
| **M1 · Alternative** | You use another provider, another model or one that runs on your own equipment. |
| **M2 · Restricted** | AI only for permitted tasks. The rest is done by people and conventional software. |
| **M3 · Reduced service** | You cover only the essentials, in order of priority, with people doing the work where appropriate. |
| **M4 · Safe stop** | You stop, because continuing would be too dangerous. |

Stopping is a legitimate choice, and it should be planned like the others.

### Decide in advance what "enough" means

For each critical process, agree on a few figures *before* you need them. The usual way to obtain them is a **business impact analysis (BIA)**: a structured conversation about what would happen if the process stopped.

| Figure | In plain words | Invented example |
|---|---|---|
| **Minimum volume** ($`Q_{\min}`$) | The least you must produce. | 200 orders per day |
| **Minimum quality** ($`q_{\min}`$) | The worst quality you can accept. | No more than 1% with errors |
| **Tolerable duration** | How long you can survive like that. | Two weeks |
| **Recovery time objective (RTO)** | How soon the service must be back. | Four hours |
| **Recovery point objective (RPO)** | How much recent data you can afford to lose. | The last 15 minutes |

The aim is **not** to reproduce everything AI does. It is to have a tested path, from each plausible problem, to a way of working that keeps the organization alive and honours its most important commitments [[11](REFERENCES.md#ref-11),[33](REFERENCES.md#ref-33)].

## Which technique for which question

If your organization already has a risk department, it probably uses some of these techniques. Do not duplicate that work. Use what already exists and add the AI perspective [[1](REFERENCES.md#ref-1),[9](REFERENCES.md#ref-9),[11](REFERENCES.md#ref-11),[16](REFERENCES.md#ref-16),[22](REFERENCES.md#ref-22),[28](REFERENCES.md#ref-28)].

| If you want to know… | You can use… | What it is |
|---|---|---|
| What is critical, and for how long we could manage without it | **BIA** (business impact analysis) | A study of the consequences of stopping each process. |
| How each part could fail | **FMEA** (failure modes and effects analysis) | A list of possible failures with their effects, severity and likelihood. |
| Which combination of failures leads to a disaster | **FTA** (fault tree analysis) | A tree that starts with the disaster and works back to its causes. |
| Which protections we have before and after | **Bow-tie** | The drawing shown above. |
| How rules, incentives and communication may create danger | **STPA** (system-theoretic process analysis) | A study of the interactions in a system, not only of its broken parts. |
| How pressure and tiredness affect people's mistakes | **HRA** (human reliability analysis) | Estimates of human error under certain conditions. It does not judge individuals. |
| How often we might lose money, and how much | **Open FAIR** | A method for expressing risk in economic terms. |
| What range of outcomes is possible | **Monte Carlo simulation** | Thousands of simulated futures, to see how much they vary. |
| Whether we would really recover | **Chaos engineering** | Causing small, controlled failures to test the response. |

Some advice when using them:

- **FMEA:** do not decide only by multiplying scores. A "3 × 4 × 2" looks precise, but the scales are only an ordering.
- **Fault trees:** do not assume that failures are independent. One cause may trigger several.
- **HRA:** adapt the estimates to your real working conditions.
- **Open FAIR:** we use it as inspiration. The financial metrics in this framework are not FAIR requirements.

**Next step:** once you know what could happen, [practise it](RESILIENCE_TESTING.md).

---

← Previous: [Glossary](GLOSSARY.md) &nbsp;|&nbsp; [Back to top](#risk-analysis) &nbsp;|&nbsp; Next: [Resilience tests](RESILIENCE_TESTING.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
