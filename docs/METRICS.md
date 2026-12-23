> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · **Metrics**
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)
>
> **Metric pages:** [B1](metrics/B1.md) · [B2](metrics/B2.md) · [B3](metrics/B3.md) · [B4](metrics/B4.md) · [B5](metrics/B5.md) · [B6](metrics/B6.md) · [B7](metrics/B7.md) · [B8](metrics/B8.md) · [B9](metrics/B9.md) · [EXP](metrics/EXP.md)

# The metric catalogue

**In short:** here are 69 proposed metrics, plus one experimental one, for finding out whether your organization is keeping the capabilities it needs. Do not try to use them all. Start with a handful, learn from them, and add more only if they help you decide something.

<details>
<summary><b>On this page</b></summary>

- [Where to begin](#where-to-begin)
- [The ten pages](#the-ten-pages)
- [How to read each metric](#how-to-read-each-metric)
- [Seven rules for measuring well](#seven-rules-for-measuring-well)
- [Symbols used in the formulas](#symbols-used-in-the-formulas)

</details>

> These are proposals. The formulas and frequencies have not been validated scientifically, and no standards body has approved them.

## Where to begin

Choose the sentence that sounds most like you.

| What worries you | Begin with | Why |
|---|---|---|
| "Only one person understands this." | [B1-01](metrics/B1.md#b1-01), [B1-02](metrics/B1.md#b1-02) | They show what nobody else could take over. |
| "Our people are forgetting how to do it." | [B2-01](metrics/B2.md#b2-01), [B2-03](metrics/B2.md#b2-03) | They compare skills with and without AI, over time. |
| "Our juniors are not learning." | [B2-09](metrics/B2.md#b2-09), [B2-10](metrics/B2.md#b2-10), [B2-08](metrics/B2.md#b2-08) | They follow the path from learner to expert. |
| "We approve what the AI says without really looking." | [B4-05](metrics/B4.md#b4-05), [B9-10](metrics/B9.md#b9-10) | They show whether there is time to review, and whether reviews catch errors. |
| "What if our AI provider fails?" | [B5-03](metrics/B5.md#b5-03), [B5-05](metrics/B5.md#b5-05) | They measure what you could sustain and how fast you could switch. |
| "We have promised too much." | [B4-06](metrics/B4.md#b4-06), [B6-04](metrics/B6.md#b6-04) | They compare your commitments with your real capacity. |
| "How do I explain this to finance?" | [B8-03](metrics/B8.md#b8-03), [B8-09](metrics/B8.md#b8-09) | They express the risk and the benefit of preparing in money. |

**If you want a minimum set,** these five give a reasonable first picture: [B1-02](metrics/B1.md#b1-02) (backup knowledge), [B2-01](metrics/B2.md#b2-01) (skills without AI), [B4-05](metrics/B4.md#b4-05) (time to review), [B5-03](metrics/B5.md#b5-03) (capacity in reduced mode) and [B9-10](metrics/B9.md#b9-10) (detecting errors). It is a suggestion for starting, not a rule.

## The ten pages

| Page | What it answers | Metrics |
|---|---|---|
| [B1 · Knowledge](metrics/B1.md) | Do we still understand our own systems and decisions? | 6 |
| [B2 · Skills and renewal](metrics/B2.md) | Can our people still do the work, and are new experts being formed? | 11 |
| [B3 · Motivation and people](metrics/B3.md) | How would people cope with a change? | 5 |
| [B4 · Productivity and quality](metrics/B4.md) | How much of our output depends on AI? | 6 |
| [B5 · Operational resilience](metrics/B5.md) | Could we keep going if AI failed? | 7 |
| [B6 · Customers](metrics/B6.md) | Could we still deliver what customers expect? | 6 |
| [B7 · Competitiveness](metrics/B7.md) | How would we compare with competitors? | 6 |
| [B8 · Economic risk](metrics/B8.md) | What could it cost, and could we afford it? | 10 |
| [B9 · Governance](metrics/B9.md) | Is someone really in control? | 12 |
| [EXP · Experimental](metrics/EXP.md) | Can people define a problem without help? | 1 |

## How to read each metric

Every metric has a code, such as *[B2-01](metrics/B2.md#b2-01)*: the block and its position within it. All of them are explained in the same way:

- **The question** it answers.
- **What it means,** with an example. The numbers in the examples are invented.
- **Calculation:** the exact definition or formula. You can skip it on a first reading.
- **How to measure it,** and how often. The frequencies are suggestions.
- **How to read it,** including the most common mistakes.
- **Sources:** the ideas it builds on and the standards it relates to. A source supports the *idea*, not our formula.

## Seven rules for measuring well

1. **Say exactly what you are measuring.** A process? A team? A service? Keep a dated list and note how important each item is.
2. **Compare similar things.** Same period, same resources, same kind of tasks and same level of quality. Otherwise the difference may have nothing to do with AI.
3. **"We don't know" is not zero.** If data are missing, write "unknown". If a division by zero appears, write "not applicable".
4. **Note where each figure comes from:** the date, the source, who is responsible and how confident you are.
5. **Protect people.** Work with groups and ranges. These metrics are not for monitoring individuals.
6. **Know what kind of signal it is.** Some metrics *warn* (less mentoring), others *describe* the present (current skills) and others show *consequences* (lost customers). If you wait for the consequences, you are late.
7. **Do not let the average hide something serious.** A critical problem is reported separately, even if everything else is going well. We call this a **critical veto**.

Adjust targets and frequencies to what is at stake. Something critical deserves more attention than something that could wait.

## Symbols used in the formulas

| Symbol | Meaning |
|---|---|
| $`w`$ | *Weight:* how much something counts, according to its importance. |
| $`\mathbb{1}[\ldots]`$ | It is worth 1 if the condition is met and 0 if it is not. It is a way of counting. |
| $`Q`$ | Quantity of work that reached the required quality. |
| $`q`$ | Level of quality. |
| $`H`$ | Hours actually worked. |
| $`\sum`$ | Add everything up. |
| $`P(\ldots)`$ | Probability of something happening. |
| $`\mathbb{E}[L]`$ | Expected loss: the average across the possible cases. |
| $`\mathrm{PV}`$ | *Present value:* what future money is worth today. |
| "normal" and "alt" | The normal way of working, and the alternative one. |

"NIST" refers to its AI risk frameworks [[1](REFERENCES.md#ref-1),[2](REFERENCES.md#ref-2),[23](REFERENCES.md#ref-23)]. References to the EU AI Act indicate a related topic and depend on whether the law applies to you [[10](REFERENCES.md#ref-10)].

---

← Previous: [Economic model](ECONOMIC_MODEL.md) &nbsp;|&nbsp; [Back to top](#the-metric-catalogue) &nbsp;|&nbsp; Next: [Metrics B1](metrics/B1.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
