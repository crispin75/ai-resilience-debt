> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · **Adoption**
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Adoption and investment

**In short:** this page helps you explain the idea to other people. It covers how it compares with other approaches, what each person gains, how to answer common objections, and how to present the investment to a board.

<details>
<summary><b>On this page</b></summary>

- [The message in 30 seconds](#the-message-in-30-seconds)
- [Three ways of adopting AI](#three-ways-of-adopting-ai)
- [What each person gains](#what-each-person-gains)
- [Why not wait?](#why-not-wait)
- [Answering common objections](#answering-common-objections)
- [The investment case](#the-investment-case)

</details>

## The message in 30 seconds

> We want to use more AI, not less. But we also want to be sure that in three years we will still understand what we do, be able to correct it and be able to continue if something fails. This lets us check that from the start, at a cost in proportion to the risk.

## Three ways of adopting AI

No approach is best for everyone. This table compares simplified versions of three. It is reasoning, not the result of a study.

| | Traditional, or with some AI help | Everything with AI, no specific controls | AI with resilience |
|---|---|---|---|
| **Productivity now** | Lower, or variable. | Potentially high. | High, after paying for some controls. |
| **Knowledge and renewal** | Not guaranteed. It may also depend on a few people. | May be lost if people stop practising. | Checked, shared and passed on. |
| **Review and authority** | Depends on how you already work. | May become superficial through overload. | Time and authority to do it properly. |
| **If AI fails** | Less exposed. | You may lose the service or the ability to provide it. | There are tested alternatives. |
| **Money** | The usual costs and risks. | Savings at first, possibly large losses later. | Value after including cost and risk. |
| **Its own dangers** | Inefficiency, difficulty growing. | Loss of knowledge, dependence, excessive expectations. | Cost, bureaucracy, badly chosen quotas. |

Look at the last row. **This framework has dangers too.** Applied without judgment, it becomes paperwork.

### "We already have DevSecOps, SRE or ITIL"

Good. Keep them. Those approaches look after security, availability, quality and delivery. This one adds three questions they do not usually ask directly:

- Are we keeping and renewing the **human ability** to direct the work?
- What would happen if we had **less AI** available?
- How do the **losses and the value** evolve over time?

If someone is already leading an AI transformation, this does not compete with them. They bring in the tools. This helps check that the benefits last.

## What each person gains

| Role | What they get |
|---|---|
| **CIO or CTO** | Productivity today, and control of the architecture and room to evolve tomorrow. |
| **CFO or board** | A business case that looks at both the short and the long term, including serious risks. |
| **Risk or security** | Evidence that controls, alternatives and recovery really work. |
| **HR** | A plan for critical skills, renewal and retention, without arbitrary staff targets. |
| **IT services companies** | A way to show the depth of their experience, by helping clients evaluate and follow up. |

## Why not wait?

Changing an AI model may take days or weeks. Training a new generation of experts takes years. If you wait until the problem is visible, the people who could have taught them may already have left.

Keeping your capabilities also keeps your options open. Nobody knows which technology will win, and you do not have to guess if you are able to change.

Is it cheaper to do this from the start than to fix it later? It seems reasonable to think so, but it has not been shown. It is worth measuring.

## Answering common objections

**"We don't want to slow down AI."**
Neither do we. This also shows where you could automate *more*, because the risk is low or under control.

**"We need savings this quarter."**
Then include them in the goals. Agree on productivity and cost targets for the pilot, and measure them from the first month.

**"AI is going to get much better."**
Probably. To take advantage of it, you will need people who can evaluate the new versions, compare them and migrate to them.

**"We don't need so many developers."**
Perhaps not. The framework does not say how many people you need. It asks which capabilities and alternatives the risk requires.

**"We already have a process with AI."**
Keep it, and reuse your tools. What this adds is measurement, continuity and an economic view.

**"This is more bureaucracy."**
It could be, if you do everything. Choose only the controls that have an effect, measure what they cost and remove those that do not help.

## The investment case

This is an example of how you could present it. **All the figures are invented.**

- The pilot costs **€120,000**, once.
- After that, the additional annual cost is **€300,000**.
- It saves **€180,000** every year, whatever happens.
- It avoids a loss of **€3 million** if a serious incident occurs. We assume there is at most one a year.
- We look at **three years**, with a discount rate of **8%**.

### An average year

```math
\text{net benefit per year} = 180{,}000 + p \times 3{,}000{,}000 - 300{,}000
```

Here $`p`$ is the probability of the incident in any one year. The result depends almost entirely on it:

| Probability per year | Net benefit per year | Annual return* | Total value over three years |
|---|---|---|---|
| 2% | −€60,000 | −20% | −€274,626 |
| 4% | €0 | 0% | −€120,000 |
| 5% | €30,000 | 10% | −€42,687 |
| 6% | €60,000 | 20% | €34,626 |
| 10% | €180,000 | 60% | €343,877 |

*\* Net benefit divided by the €300,000 annual cost. It does not include the pilot.*

### How to read it

- With a probability of **4%**, each year pays for itself, but you do not recover the pilot.
- You need about **5.55%** to recover everything in three years.
- With 10%, the investment is clearly worthwhile.

The total value is the *net present value* (NPV). It includes the pilot and gives less weight to the later years:

```math
\mathrm{NPV} = -120{,}000 + \sum_{t=1}^{3} \frac{\text{net benefit per year}}{1.08^{t}}
```

**The right question for the board** is not "is the probability exactly 5.55%?", because nobody knows. It is "do we believe it is clearly above or clearly below that?".

### Before approving it

Agree on what you want to see at the end of the pilot. For example:

- A complete list of the critical components.
- Verified knowledge and substitutes for them.
- A policy for sharing work, already in use.
- Two exercises carried out.
- Known recovery times and minimum capacity.
- A comparison of productivity and quality.
- A plan for what remains.

You may see targets such as "coverage from 60% to 100%", "recovery from 8 to 4 hours" or "autonomy from 40% to 75%". They are examples. Set your own.

### When not to invest

It may not be worth it if the risk is low, the controls are expensive or there is a simpler solution. Saying so makes the rest of your proposal more credible.

There is one exception. In critical processes, a poor average return does not free you from legal obligations, or from risks that you simply cannot accept.

---

← Previous: [Tools and data](DIAGNOSTIC_TOOLING.md) &nbsp;|&nbsp; [Back to top](#adoption-and-investment) &nbsp;|&nbsp; Next: [Standards](STANDARDS_CROSSWALK.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
