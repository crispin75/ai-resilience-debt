> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · **Framework** · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# The framework

**In short:** this page explains how AI Resilience Debt builds up, which nine areas to look at, and what to change in everyday work: who does which tasks, how people keep learning, and how to make sure that human oversight is real and not just a signature.

<details>
<summary><b>On this page</b></summary>

- [Nine areas to look at](#nine-areas-to-look-at)
- [How the debt builds up](#how-the-debt-builds-up)
- [Fitting it into the way you already work](#fitting-it-into-the-way-you-already-work)
- [Sharing work between people and AI](#sharing-work-between-people-and-ai)
- [Helping people learn and grow](#helping-people-learn-and-grow)
- [Making human oversight real](#making-human-oversight-real)
- [Expectations, people and time](#expectations-people-and-time)

</details>

## Nine areas to look at

The debt can appear in very different places, so we group them into nine areas, called *blocks*. Each has its own set of [metrics](METRICS.md).

| Block | The question behind it | Metrics |
|---|---|---|
| [B1 · Knowledge](metrics/B1.md) | Do we still understand our own systems and decisions? | 6 |
| [B2 · Skills and renewal](metrics/B2.md) | Can our people still do the work, and are new experts being formed? | 11 |
| [B3 · Motivation and people](metrics/B3.md) | How would people cope with a change in how they use AI? | 5 |
| [B4 · Productivity and quality](metrics/B4.md) | How much of our output and quality depends on AI? | 6 |
| [B5 · Operational resilience](metrics/B5.md) | Could we keep going, and recover, if AI failed? | 7 |
| [B6 · Customers](metrics/B6.md) | What do customers now expect, and could we still deliver it? | 6 |
| [B7 · Competitiveness](metrics/B7.md) | How would we compare with our competitors in a disruption? | 6 |
| [B8 · Economic risk](metrics/B8.md) | What could it cost us, and could we afford it? | 10 |
| [B9 · Governance](metrics/B9.md) | Is someone really in control, and is the debt growing or shrinking? | 12 |

That makes 69 proposed metrics, plus [one experimental metric](metrics/EXP.md). **You are not expected to use them all.** Choose the few that match your risks.

The areas overlap, because one cause can show up in several of them. If an expert leaves, it affects knowledge, recovery time and cost at once. That is useful for understanding a problem, but when you add up money, count each loss only once.

### Another way to see it: four things to preserve

1. **What we know:** our understanding of systems, processes and decisions.
2. **What we can do:** the skills to act on that knowledge.
3. **How we renew it:** the ways people learn and pass knowledge on.
4. **How we use it:** the real ability to question, decide and intervene.

The first two are the easiest to notice. The last two are the easiest to lose without noticing.

## How the debt builds up

Adopting AI changes two things at once: **what you are able to do yourself** and **what the business asks of you**. Those changes can be good. AI can free time for learning and improve quality. The trouble starts when your own capability shrinks while demand grows.

There are six typical paths:

| What happens | How it works | An early sign |
|---|---|---|
| **The system outgrows our understanding** | AI produces new material faster than people can absorb it. | Knowledge grows more slowly than it needs to ([B1-05](metrics/B1.md#b1-05)), or coverage falls ([B1-01](metrics/B1.md#b1-01)). |
| **People stop learning** | The tasks that used to train beginners go to AI. | Less hands-on experience, mentoring and transfer ([B2-09](metrics/B2.md#b2-09), [B2-10](metrics/B2.md#b2-10), [B2-11](metrics/B2.md#b2-11)), long before experts run short ([B2-08](metrics/B2.md#b2-08)). |
| **Oversight becomes a formality** | There is more to review, but not more time or authority to review it. | A shortage of review hours ([B4-05](metrics/B4.md#b4-05)), or weak results in [B9-10](metrics/B9.md#b9-10), [B9-11](metrics/B9.md#b9-11) and [B9-12](metrics/B9.md#b9-12). |
| **Promises rise to match AI speed** | The new pace becomes the normal target in budgets and contracts. | Commitments above what you could sustain without AI ([B4-06](metrics/B4.md#b4-06), [B5-03](metrics/B5.md#b5-03)). |
| **Going back is painful** | Resuming old tasks requires retraining and is discouraging. | Long recovery times, cost, lower motivation ([B2-04](metrics/B2.md#b2-04), [B2-05](metrics/B2.md#b2-05), [B3-01](metrics/B3.md#b3-01), [B3-05](metrics/B3.md#b3-05)). |
| **It finally hits the business** | A failure or restriction turns the hidden gap into real losses. | Effects on [customers](metrics/B6.md), [market](metrics/B7.md) and [money](metrics/B8.md). |

These are roughly in the order in which you could notice them. By the last one, the debt is expensive to fix. That is why the early signs matter.

### Think of a bathtub

The amount of debt at any moment is like the water in a bathtub. New gaps pour water in, and closing gaps drains it. What matters is not only the level, but whether it is rising.

```math
\text{gaps next period} = \text{gaps now} + \text{new gaps} + \text{gaps that got worse} - \text{gaps we have verifiably closed}
```

You may also decide to raise your targets, or to include more systems. Record that separately, so that a change in the rules is not mistaken for a change in reality. And only add gaps together if they are measured in the same unit, or if you have converted them into the cost of fixing them.

Skills work the same way:

```math
\text{skills next period} = \text{skills now} + \text{learning} + \text{transfer} + \text{hiring} - \text{forgetting} - \text{departures}
```

*Transfer* means that one person teaches another. It creates no new knowledge, but it does protect the organization, because more people can now do the job. How strong each of these effects is must be measured in your own organization. There are no universal numbers.

**We are not claiming that AI necessarily causes more mistakes.** The point is that *any* mistake becomes more dangerous when an organization takes longer to notice it, contain it and recover.

## Fitting it into the way you already work

You do not need a new department or a parallel process. This framework is an extra layer on top of how you already develop software, run services or manage projects. It started in software engineering, but it also applies to bids, legal work, financial services, customer support and other knowledge-based work.

| When you are… | Add this | What you should be able to show |
|---|---|---|
| **Planning** | List the important components, risks, dependencies and skills. | A simple map of who knows what, and what is critical. |
| **Assigning work** | Decide who leads each task: AI, a person, or someone learning. Reserve time for review. | Who led, who is responsible, and why. |
| **Designing** | Make sure several experienced people can reason about the important decisions. | A short record of the decision, the options considered and the reasons. |
| **Building** | Use AI to go faster, and keep some representative work in human hands. | The result, who took part and who reviewed it. |
| **Checking** | Run your usual tests, plus an independent check when the risk justifies it. | Test results and a competent review. |
| **Operating** | Prepare alternatives, decide who can stop the system, and practise. | Results and timings of the exercises. |
| **Reviewing** | Look at the gaps again and adjust work and training. | An updated list of gaps, actions and repeated tests. |

### "Do we have to understand all the code?"

As an organization, yes. As an individual, no.

It means that **no critical part is a mystery to everyone**, and that more than one person understands the parts that matter most. Nobody has to memorize every line. But several senior people should be able to explain how the whole thing fits together, why the main decisions were made, and what might break if something changed.

## Sharing work between people and AI

If AI does all the ordinary work, people lose practice. If people keep only the cases that AI cannot solve, they face the hardest problems without the everyday experience needed to solve them.

So the advice is to **keep a varied sample of real work in human hands**: some easy, some medium, some hard. It is like a pilot who normally uses the autopilot but still flies manually from time to time. The purpose is to keep skills alive and be ready for problems. It is not a quota to protect jobs.

### An illustrative starting point

This table shows what share of work people might lead, by type and size of task.

| Type of task | Small | Medium | Large |
|---|---|---|---|
| New features | 10% | 15% | 20% |
| Fixing bugs | 15% | 20% | 25% |
| Improving existing code | 10% | 20% | 25% |
| Connecting systems | 10% | 20% | 30% |
| Security | 20% | 30% | 40% |
| Performance | 15% | 25% | 35% |
| Architecture | 30% | 50% | 80% |

**Do not copy these numbers.** They come from early drafts, not from experiments. They only illustrate a pattern: the larger and more far-reaching the task, the more human involvement it may deserve. Adjust them to your field, the difficulty of the work and what is at stake.

### Four ways of working

- **AI leads.** AI does most of the work, and a person is responsible for the result.
- **A person leads.** The person defines the problem, reasons and decides. AI helps within limits.
- **Guided learning.** Someone less experienced does the work and explains it, supported by an expert.
- **Independent test.** The AI being evaluated is put aside for a while, to see what people can do without it. This is an occasional exercise. It does not mean banning AI from normal work.

### Choosing a good sample

- **Group similar tasks** by area, type, size, difficulty and importance, and make sure people practise in every group that matters.
- **Use simulations** for situations that are rare but serious. You cannot wait for a real disaster in order to practise.
- **Assign tasks for a reason:** who needs to learn or refresh this, and who can support them?
- **Measure effort in hours, or something equivalent,** not in number of tickets. Ten tiny tasks are not worth the same as one large one.
- **Review the split** when the technology changes or people leave.

To calculate the split more formally, see [allocation optimization](ALLOCATION_OPTIMIZATION.md).

## Helping people learn and grow

### Where do senior people come from?

They come from junior people who had the chance to do real work, get it wrong safely, and receive guidance. If those opportunities vanish, no hiring plan will fully make up for it.

Make a list of the **experiences** each role needs: working on an unclear problem, diagnosing a failure, designing something, handling an incident, making an architectural decision, talking to users. Then check that people are really getting them. Learners should perform the task, watch others, receive feedback and finally show that they can do it alone.

Documents and AI assistants help, but they do not guarantee that this kind of practical knowledge is passed on [[4](REFERENCES.md#ref-4),[13](REFERENCES.md#ref-13),[14](REFERENCES.md#ref-14),[25](REFERENCES.md#ref-25)].

### A succession plan worth having

It answers five questions:

1. For each critical part, who is the expert and who could replace them?
2. What must a person be able to *do* to count as junior, intermediate or senior? (Years in the job are not enough.)
3. How long does it take to get there?
4. How much time do our experts really have for teaching?
5. Who is likely to leave, and when?

Mentoring is work. Give it time in the schedule, and recognize it.

### What happens if nobody is replaced

Take 100 senior professionals, and suppose 10% leave each year.

| Year | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| Nobody replaces them | 100 | 81 | 66 | 53 | 43 | 35 |
| Ten new seniors each year | 100 | 100 | 100 | 100 | 100 | 100 |

Without replacement, only about **35 remain after ten years**, following $`S(t) = 100 \times 0.9^{t}`$. The model is deliberately simple. Real life is harder, because training someone takes years: you have to start long before the gap appears.

## Making human oversight real

"There is a human in the loop" sounds reassuring. But a person who has 300 results to approve before lunch, no permission to stop the process, and a boss who dislikes delays, is not really overseeing anything.

Real oversight needs **knowledge, time, permission and safety**. *Safety* here means being able to disagree without fear of consequences. There should be a clear way to raise a concern, protection for those who do, and a record of how it was resolved. Do not reward people for the *number* of objections they make, and do not punish a well-argued disagreement [[17](REFERENCES.md#ref-17),[26](REFERENCES.md#ref-26),[27](REFERENCES.md#ref-27)].

Someone overseeing AI should be able to do five things:

| Ability | What it looks like in practice |
|---|---|
| **Detect** | Spot the wrong results in a mixture of right and wrong ones. |
| **Challenge** | Explain with evidence why something is wrong, not just "I would do it differently". |
| **Intervene** | Stop, change, contain or undo it before serious harm is done. |
| **Escalate** | Get a decision from the right person in time. |
| **Learn** | Improve the controls, share the lesson and test again. |

### When it cannot be undone

Some AI systems do not just suggest: they *act*. They send payments, delete data or change settings. If an action cannot be reversed, a person checking afterwards arrives too late.

In those cases, put the protection **before** the action: limit what the system is allowed to do, separate responsibilities, make its activity visible, and add independent technical safeguards as well as human ones.

## Expectations, people and time

### The productivity ratchet

A ratchet is a tool that turns in only one direction. Productivity expectations behave in a similar way.

AI makes a team faster. The new speed goes into the targets, then the budget, then the customer contract. Soon nobody remembers that it was ever extraordinary. The team may still have all its old skills and yet be unable to meet its commitments without AI. The [bid office example](CASE_STUDIES.md#a-worked-example-the-office-that-writes-bids) shows this with numbers.

A disruption may affect your whole industry, but not everyone will cope equally well. The organizations that adapt fastest may win the customers that others cannot serve. Preparation therefore avoids losses, and can also create opportunities.

### How people experience the change

Experiments suggest that when people go back from working with AI to working alone, their motivation may fall and their boredom may rise [[6](REFERENCES.md#ref-6)]. These are short-term results and do not prove a lasting effect on organizations. Still, it is wise to ask people how they feel, plan the workload and explain what is going on.

Customers adapt too. We judge a service by comparing it with what we *expected* [[15](REFERENCES.md#ref-15)]. If AI has raised those expectations, a service that is still better than it was three years ago can feel like a disappointment.

### Two horizons

- **In 90 days,** find where automation brings the most value, measure results, test a few things and show something concrete. The [implementation playbook](IMPLEMENTATION_PLAYBOOK.md) explains how.
- **In three to five years,** look at whether you can still innovate, work autonomously, recover from problems and develop talent.

When everyone has access to similar tools [[8](REFERENCES.md#ref-8)], the tools stop being an advantage. The difference will be who can keep adapting.

---

← Previous: [Case studies](CASE_STUDIES.md) &nbsp;|&nbsp; [Back to top](#the-framework) &nbsp;|&nbsp; Next: [Glossary](GLOSSARY.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
