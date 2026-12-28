> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · **ARDI index** · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# The ARDI index

**In short:** the *AI Resilience Debt Index* (ARDI) summarizes several gaps in one figure from 0 to 100, where **lower is better**. It can help you follow a trend. It can also mislead you if you trust it too soon, so this page explains both how to build it and when not to use it.

<details>
<summary><b>On this page</b></summary>

- [Do you need an index?](#do-you-need-an-index)
- [How to calculate it, step by step](#how-to-calculate-it-step-by-step)
- [Choosing the weights](#choosing-the-weights)
- [Calibrating: does the number mean anything?](#calibrating-does-the-number-mean-anything)
- [And if it does not work?](#and-if-it-does-not-work)

</details>

## Do you need an index?

Probably not at the beginning. A list of your gaps, ordered by importance, will tell you more about what to do tomorrow.

An index becomes useful when you want to follow progress over time or give management an overview. Even then, think of it as a car's dashboard light: it tells you to look, not what is broken.

Two clarifications:

- **It is not a safety score.** An ARDI of 20 does not mean "80% safe". It means you are relatively close to the targets *you* set.
- **Not all 69 metrics go in.** Some are causes, others consequences, others money or limits. Mixing them all would count the same problem several times.

## How to calculate it, step by step

### Step 1. Turn each metric into a distance

Metrics come in different units: percentages, hours, people. To combine them, we turn each into a **distance from the target**, called $`d`$:

- **0** means you have reached the target.
- **1** means you are at the worst limit you have set, or beyond it.

For each metric you need two reference points: the **target** and the **worst limit**.

**Example where more is better.** You want 100% coverage, the worst limit is 60%, and today you are at 80%. You are exactly halfway:

```math
d = \frac{100 - 80}{100 - 60} = 0.50
```

**Example where less is better.** You want to recover in 4 hours, the worst limit is 12, and today you need 8. You are also halfway:

```math
d = \frac{8 - 4}{12 - 4} = 0.50
```

This is how a percentage and a number of hours become comparable.

**Special cases**

- *Yes or no:* 0 if it is met, 1 if it is not.
- *A suitable range* ("between 5 and 10"): measure the distance to the nearest edge of the range.
- *You do not know:* do not make up a value. Mark it as unknown. We will come back to this in step 3.

<details>
<summary><b>The general formulas</b></summary>

When more is better, with target $`T`$ and worst limit $`L < T`$:

```math
d = \mathrm{clip}\left(\frac{T - m}{T - L},\; 0,\; 1\right)
```

When less is better, with target $`T`$ and worst limit $`U > T`$:

```math
d = \mathrm{clip}\left(\frac{m - T}{U - T},\; 0,\; 1\right)
```

Here $`m`$ is your current value. *Clip* means that the result is never allowed to fall below 0 or rise above 1.

</details>

### Step 2. Combine the distances within each block

Calculate a weighted average for each block, so that the most important metrics count for more:

```math
\mathrm{ARDI}_b = 100 \times \frac{\sum_i w_i d_i}{\sum_i w_i}
```

*An invented example.* In the knowledge block you have two metrics. Coverage has a distance of 0.5 and a weight of 3. Freshness has a distance of 0.2 and a weight of 1. The result is 100 × (3 × 0.5 + 1 × 0.2) ÷ 4 = **42.5**.

### Step 3. Say how much you really know

Next to each result, show the **evidence coverage**: how much of the total weight has real data behind it.

```math
c_b = \frac{\sum \text{weights of the metrics you have measured}}{\sum \text{weights of all the metrics you should have}}
```

If you have measured metrics that account for 4 out of 10 points of weight, your coverage is 40%. With so little, it is better not to publish the index. A good number based on missing data is worse than no number at all.

### Step 4. Put critical problems first

Suppose everything is going well except that nobody can replace the person responsible for payments. The average may look excellent, and you are still in danger.

That is why a **critical veto** is always shown separately and is *not* balanced out by good results elsewhere.

### What to show, in order

1. Any critical vetoes.
2. The result of each block, with its evidence coverage.
3. How uncertain the figures are.
4. Only then, and only if it has been calibrated, a global index.

## Choosing the weights

There is no correct set of weights for everyone. An early prototype used the following six:

| Aspect | Weight |
|---|---|
| Coverage | 25% |
| Backup (redundancy) | 20% |
| Autonomy | 20% |
| Architecture | 15% |
| Freshness | 10% |
| Generational renewal | 10% |

We keep them only as history. **They have not been validated, and they were not designed for the current catalogue,** so please do not apply them to it directly.

When you choose your own, try several approaches: the same weight for everything, weights proposed by experts and weights based on data. If the conclusions change completely depending on which you use, the index is not yet reliable.

## Calibrating: does the number mean anything?

*Calibrating* means checking that the index reflects reality. Ask yourself these questions:

| Question | How to check it |
|---|---|
| **Are we using the right metrics?** | Remove those that repeat others, and those that are decisions rather than results. Keep the economic ones on a separate dashboard. |
| **Would we get the same result again?** | Repeat tests, and compare what different assessors say. Make missing data visible. |
| **Does it depend too much on our choices?** | Change the weights, limits and periods. Does the order of priorities stay the same? |
| **Does it predict anything real?** | Check whether areas with a worse index really recover more slowly or lose more. |
| **Are we counting the same thing twice?** | Draw which metrics cause which. Choose one that represents each group. |
| **Is it fair?** | Look for differences by role or resources. Remove anything that encourages surveillance or pointless work. |
| **Can we explain how it has changed?** | Keep versions of the weights and limits, and who approved them. Recalculate the past where appropriate. |

Try it on processes of different importance, and with different levels of dependency. Ideally, also in several organizations.

### One cause, five symptoms

Why so much insistence on not counting twice? Look at this chain:

```mermaid
flowchart LR
  A["Less mentoring<br/>B2-10"] --> B["Less knowledge<br/>passed on<br/>B2-11"]
  B --> C["Fewer skills<br/>B2-02"]
  C --> D["Slower<br/>recovery<br/>B5-01"]
  D --> E["Higher<br/>expected loss<br/>B8-03"]
```

There are five metrics but **only one problem**. Looking at all five helps you understand it. Adding the loss up five times would make it look five times bigger. Give each cost a unique identifier, so that it appears only once.

## And if it does not work?

If, after trying, you cannot obtain an index that means something, **do not force it**. Keep the list of gaps and the critical vetoes. It is a perfectly good result, and more honest than a number nobody can defend.

---

← Previous: [Sharing work](ALLOCATION_OPTIMIZATION.md) &nbsp;|&nbsp; [Back to top](#the-ardi-index) &nbsp;|&nbsp; Next: [Tools and data](DIAGNOSTIC_TOOLING.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
