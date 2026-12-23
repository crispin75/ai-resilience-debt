> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** **90-day playbook** · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Implementation playbook

**In short:** a plan for trying the framework in **90 days**, with one or two processes, a small team and a clear decision at the end: extend it, change it or stop.

<details>
<summary><b>On this page</b></summary>

- [Before you begin: five decisions](#before-you-begin-five-decisions)
- [Days 1 to 30: understand where you are](#days-1-to-30-understand-where-you-are)
- [Days 31 to 60: make changes](#days-31-to-60-make-changes)
- [Days 61 to 90: test it and decide](#days-61-to-90-test-it-and-decide)
- [The decision at the end](#the-decision-at-the-end)
- [Who does what](#who-does-what)
- [A dashboard management will read](#a-dashboard-management-will-read)
- [Finding out whether the framework really works](#finding-out-whether-the-framework-really-works)

</details>

## Before you begin: five decisions

Give yourself a few days to agree on this:

1. **Who supports it?** You need someone in management who will make time for it and defend it.
2. **Where do we try it?** Choose something that matters but is manageable. Avoid both the most critical system and one nobody cares about.
3. **What do we want to achieve?** Write down two or three goals, including at least one about productivity or cost.
4. **How will we protect people's data?** Decide it now, and explain it to those involved.
5. **How will we know whether it worked?** Agree on this *before* seeing any results.

At the end you should have one page with the goals, the scope and the people responsible.

## Days 1 to 30: understand where you are

*The question for this month: what do we depend on, and what would happen if it failed?*

- **List** the important components and what they depend on.
- **Decide what "enough" means:** minimum volume and quality, and maximum recovery time. There is [a table to help you](RISK_ANALYSIS.md#decide-in-advance-what-enough-means).
- **Find out who knows what.** Look for the parts that depend on one person.
- **Choose a few metrics.** [Five are enough to begin](METRICS.md#where-to-begin).
- **Run one or two simple tests.**
- **Take a "before" photograph:** current productivity, quality, cost and skills.

**You finish with:** a map of risks and gaps, and starting values to compare with later.

## Days 31 to 60: make changes

*The question for this month: which gaps do we close first?*

- **Decide how to share the work** between people and AI, using [the six steps](ALLOCATION_OPTIMIZATION.md#the-practical-method-six-steps).
- **Reserve time** for practice and mentoring. If it is not in the schedule, it will not happen.
- **Prepare substitutes** for the most fragile points.
- **Make review real:** competent people with enough time.
- **Make sure someone can stop the system,** and knows how.
- **Prepare an alternative** in case AI is unavailable.

**You finish with:** tasks labelled by who leads them, a succession plan and working controls.

## Days 61 to 90: test it and decide

*The question for this month: does it work, and is it worth it?*

- **Practise** working with the alternative and changing provider.
- **Check the oversight:** do people notice errors, and can they stop the process?
- **Compare** productivity, quality and cost with the starting values.
- **Calculate** what it has cost and what it brings. [The economic model](ECONOMIC_MODEL.md) can help.
- **List** the gaps that remain.

**You finish with:** results, an economic case and a decision.

## The decision at the end

| If you find that… | Then… |
|---|---|
| The critical parts are covered, the alternative works, oversight is effective and the numbers make sense | **Extend it** to other areas. |
| There is still a serious problem unsolved | **Solve that first.** Do not extend it yet. |
| It works, but costs too much or brings little | **Redesign it,** or do not extend it. |

Do not demand "a 20% better ARDI". An arbitrary target encourages people to improve the number rather than the reality.

### After that

Extend it gradually, starting with whatever is most important. Repeat the tests every quarter and whenever there is a significant change. If you need outside help, ask for specific things: an initial assessment, setting up controls or evaluating the pilot. And be wary of anyone who sells fear or promises results that have not been demonstrated.

## Who does what

In a small organization, one person may play several roles.

| Role | Responsible for |
|---|---|
| **Board or management** | Deciding how much risk is acceptable, setting goals, providing money and following up exceptions. |
| **CIO or process owner** | The inventory, the plan, capacity, quality and continuity. |
| **Architecture and operations** | Skills, substitutes, technical checks, exercises and recovery. |
| **HR and training** | Succession, mentoring, support for people during changes, and privacy. |
| **Finance and risk** | Scenarios, costs, assumptions and remaining risk. |
| **Risk control and compliance** | Reviewing the controls independently and checking which rules apply. |
| **Internal audit** | Giving management an independent opinion [[34](REFERENCES.md#ref-34)]. |

The last three correspond to an idea known as the *Three Lines Model*: those who do the work, those who supervise it and those who audit it should not all be the same people.

## A dashboard management will read

Do not show 69 metrics. Choose those that match your risks and answer these questions on a single page:

1. **Are we getting value?** Production, quality and cost.
2. **Do we still know how to do it?** Knowledge of critical parts, substitutes and renewal.
3. **Could we keep going?** What we could sustain without AI, compared with the minimum.
4. **Is oversight working?** Errors detected, and ability to stop.
5. **What worries us most?** Serious gaps and possible losses.
6. **What are we doing about it?** Actions, responsible people and next review.

Keep the details available for anyone who wants to look further.

## Finding out whether the framework really works

A 90-day pilot will tell you whether it is useful *to you*. It will not prove that the framework works in general. For that, more serious research is needed, and we encourage it.

A good study would last **12 to 24 months** and compare three groups:

1. teams that work in a traditional way;
2. teams that use AI intensively, with no additional controls;
3. teams that use AI together with this framework.

To make the comparison fair:

- Measure the starting point, and assign teams at random where possible.
- Take into account differences in experience, complexity, maturity, AI model, demand and turnover.
- Measure the benefits, and also the **costs of the framework itself**: bureaucracy, false alarms and lost productivity.
- Write down what you expect to find *before* you begin.
- Publish the results even if they are negative.

And remember that two things happening at the same time does not mean that one causes the other.

---

← Previous: [Metrics EXP](metrics/EXP.md) &nbsp;|&nbsp; [Back to top](#implementation-playbook) &nbsp;|&nbsp; Next: [Sharing work](ALLOCATION_OPTIMIZATION.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
