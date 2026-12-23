> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · **Resilience tests** · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Human Resilience Tests

**In short:** a Human Resilience Test is like a fire drill for working with AI. You create a safe, controlled situation, see how the organization responds, fix what did not work and try again. The aim is to improve the organization, never to catch people out.

<details>
<summary><b>On this page</b></summary>

- [Why practise?](#why-practise)
- [Ten exercises to choose from](#ten-exercises-to-choose-from)
- [How to run one, step by step](#how-to-run-one-step-by-step)
- [A complete example](#a-complete-example)
- [Three rules for doing it well](#three-rules-for-doing-it-well)

</details>

## Why practise?

Everyone believes they could manage without AI, or that they would notice a serious mistake. Until you try, that is only an opinion. A small exercise often reveals ordinary things that no document mentions: a password nobody has, a step only one person knows, an alternative that takes three days instead of three hours.

## Ten exercises to choose from

You do not need to do them all. Start with the one linked to your greatest concern.

| Exercise | How it works | You pass if… |
|---|---|---|
| **1. Put the assistant aside** | People solve a representative set of tasks without the AI being tested. | They achieve the agreed quality in the agreed time. |
| **2. The expert is away** | Pretend the main expert is unavailable. | The substitute can explain the system, diagnose a problem and make a safe change. |
| **3. The AI is wrong** | Mix some incorrect AI answers with correct ones. | People find the wrong ones and explain why. Also record how often they reject a correct one. |
| **4. Press the stop button** | Simulate a situation that must be stopped, undone or contained. | Someone does it correctly and in time. |
| **5. Raise the alarm** | Someone reports a justified concern. | It reaches a responsible person and gets an answer in time. |
| **6. Change provider** | Switch to another model or supplier. | The essential service returns with verified quality. |
| **7. Work in reduced mode** | Operate for a while with the alternative way of working. | You stay above the minimum volume and quality for the *whole* period: $`Q_{\text{alt}} \geq Q_{\min}`$ and $`q_{\text{alt}} \geq q_{\min}`$. |
| **8. Pass it on** | A junior learns something important from an expert. | They can explain it back, and later do it without help. |
| **9. Change something that affects everything** | Senior people plan a change that touches several systems. | They foresee the impact, compare options and justify their choice. |
| **10. An unclear problem** *(experimental)* | Present a confusing situation with no obvious question. | Assessors who do not know who wrote each answer rate how well the problem was defined. See [EXP-01](metrics/EXP.md). |

In exercise 7, a brief moment at full speed is not enough. What counts is a pace that people can sustain.

## How to run one, step by step

### Before

1. **Write down what you want to find out.** For example: "We believe the support team can handle urgent cases for one day without the assistant."
2. **Describe the situation:** which process, which tools are allowed, which tasks, and for how long.
3. **Agree what success looks like,** before you begin. Otherwise it is tempting to adjust the goal to the result.
4. **Name an independent person** to run it, not someone who will be judged by the outcome.
5. **Make it safe.** Use a test environment, separate from the real one, with invented or authorized data. Decide in advance when to stop.

### During

6. **Compare like with like.** If you test with and without AI, use tasks of similar difficulty and vary the order. If everyone solves the same task twice, the second time will be easier.
7. **Write down what happens:** times, quality, decisions, doubts, and anything that limits your conclusions.

### After

8. **Talk about it calmly.** What surprised us? What got in the way?
9. **Fix it.** Assign each improvement to someone, with a date.
10. **Repeat the exercise.** A problem is solved when the new test shows it, not when the task is marked as done.

## A complete example

*This example is invented.*

> **Question:** could our claims team work for one day without the AI that summarizes files?
>
> **Success:** at least 60 urgent claims processed, with no more than 2% containing errors.
>
> **What happened:** 48 claims, with 1% errors. Quality was fine, but volume was not. Two people did not have access to the original archive and lost the whole morning.
>
> **What was changed:** access was corrected, and a short guide was written to decide which claims go first.
>
> **Second attempt, one month later:** 66 claims, 1.5% errors. Passed.

The main obstacle was not a lack of skill. It was a missing permission. That is the kind of thing a drill uncovers.

## Three rules for doing it well

**Test the organization, not the person.** Do not use the results for individual rankings, monitoring or discipline. If people feel watched, they will hide problems, and you will learn nothing. Collect only the data you need, and group it.

**A critical failure is not balanced by easy successes.** If nine exercises go well but nobody could stop the system in the tenth, the set has *not* been passed.

**Respect the people taking part.** Tell them the purpose, give them time for it, and share what was learned.

**Related pages:** the results feed [B5-06](metrics/B5.md#b5-06) and several other [metrics](METRICS.md). To decide what to test first, use the [risk analysis](RISK_ANALYSIS.md).

---

← Previous: [Risk analysis](RISK_ANALYSIS.md) &nbsp;|&nbsp; [Back to top](#human-resilience-tests) &nbsp;|&nbsp; Next: [Economic model](ECONOMIC_MODEL.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
