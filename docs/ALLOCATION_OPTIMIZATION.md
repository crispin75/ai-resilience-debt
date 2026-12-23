> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · **Sharing work** · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Allocation optimization

**In short:** how much work should AI do, and how much should people lead? This page gives you a practical method you can use now, without mathematics, and a formal model for those who have enough data to use it.

<details>
<summary><b>On this page</b></summary>

- [What "the best split" means](#what-the-best-split-means)
- [The practical method: six steps](#the-practical-method-six-steps)
- [Limits you should not cross](#limits-you-should-not-cross)
- [The formal model](#the-formal-model)

</details>

> Read [Sharing work between people and AI](FRAMEWORK.md#sharing-work-between-people-and-ai) first. It explains the reasons behind all this.

## What "the best split" means

It is tempting to look for the split that produces most, or the one with the lowest payroll. Both forget something: skills that fade, reviews that nobody has time for, and what it costs to recover from a failure.

The best split is the one that gives you the **most value over time**, while staying within the limits you have set. For something unimportant, that may mean automating almost everything. For something critical, it may mean keeping much more in human hands.

## The practical method: six steps

You can start with this today.

1. **Stop where there is a critical problem.** If nobody can replace a key person, or nobody can stop the system, do not automate that area any further until it is solved.
2. **Order your gaps.** Ask three questions: how serious is it? How urgent? And how much would people learn by working on it?
3. **Reserve the most valuable practice.** Some tasks teach a great deal and appear rarely. Do not let them go to AI by default. Give them to someone who needs to learn, with a mentor.
4. **Automate more where it is going well.** If an area shows that it is under control and brings value, go further.
5. **Review every quarter,** and after each test. The right split today may not be right in six months.
6. **Only when you have good data, use mathematics.** Even then, a person decides and must be able to explain why.

### An example

*Invented, to show the reasoning.* A team divides its work into three areas:

| Area | What they see | Decision |
|---|---|---|
| **Internal reports** | Low importance. Errors are easy to spot. | Automate almost all of it. |
| **Customer invoices** | Important, but well understood and well tested. | AI leads and a person reviews. Juniors handle a varied sample. |
| **Payment engine** | Critical. Only one person understands it. | No more automation for now. First, train a second person using real tasks. |

Three areas, three different answers. A single percentage for the whole team would have been wrong for all of them.

## Limits you should not cross

Whatever split you choose, check that it respects all of these:

- **Knowledge:** each critical component is understood by enough people, and there is a minimum number of substitutes.
- **Learning:** learners get the experiences and mentoring they need, and there will be enough senior people in the future.
- **Review:** the work to be checked fits into the time available, and people really can intervene and raise concerns.
- **Continuity:** without AI, you would still achieve the minimum volume and quality, and would recover in time.
- **Risk:** what remains is acceptable, including in the worst cases.
- **Reality:** staff, budget, the order of tasks, the law and contracts.

## The formal model

*This part is for people with experience in optimization. Everyone else can stop here.*

**What you decide,** for each type of task $`s`$ and period $`t`$:

| Variable | Meaning |
|---|---|
| $`x_{s,t}`$ | Share of work led by people |
| $`a_{s,t}`$ | Share of work led by AI |
| $`g_{s,t}`$ | Share of work used for guided learning |
| $`h_t`$ | Capacity for mentoring |
| $`v_t`$ | Capacity for review |
| $`z_t`$ | Investment in alternatives |

The first three add up to the whole: $`x_{s,t} + a_{s,t} + g_{s,t} = 1`$. Independent tests, without the AI, are planned separately.

**What you are looking for:** the greatest value over time, once costs and remaining losses are subtracted, and giving less weight to the distant future.

```math
\max_{x,a,g,h,v,z}\; \sum_t \frac{\mathbb{E}\big[\text{benefits}(x,a,g,h,v,z) - \text{costs} - \text{residual losses}\big]}{(1+r)^t}
```

**Within which limits:** those in the previous section. Three of them expressed mathematically:

- Enough substitutes: $`n_i \geq n_{i,\min}`$.
- Enough volume and quality in the alternative mode: $`Q_{\text{alt}} \geq Q_{\min}`$ and $`q_{\text{alt}} \geq q_{\min}`$.
- Recovery on time: $`\text{recovery} \leq \mathrm{RTO}`$.

**The hard part** is not solving the equation. It is knowing how benefits, learning, forgetting, review and recovery respond to each decision. You have to estimate that from your own tests and data. With enough evidence, you can try linear or integer programming, or methods that look for solutions that work well in many scenarios.

**Be careful with the result.** It is a recommendation based on assumptions. If the assumptions are weak, so is the answer, however many decimals it has.

---

← Previous: [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) &nbsp;|&nbsp; [Back to top](#allocation-optimization) &nbsp;|&nbsp; Next: [ARDI index](INDEX_CALIBRATION.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
