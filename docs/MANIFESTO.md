> [🏠 Home](../README.md)
>
> **Understand:** **Manifesto** · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# The Manifesto

**In short:** AI can make an organization faster and better. It can also, quietly, leave that organization unable to understand, check or continue its own work. We call that hidden gap **AI Resilience Debt**. This page explains what it is, what it is not, and the ten principles we propose for avoiding it.

<details>
<summary><b>On this page</b></summary>

- [The idea in one story](#the-idea-in-one-story)
- [What AI Resilience Debt means](#what-ai-resilience-debt-means)
- [Depending on AI is not the problem](#depending-on-ai-is-not-the-problem)
- [How it differs from similar ideas](#how-it-differs-from-similar-ideas)
- [The ten principles](#the-ten-principles)
- [The thought to take away](#the-thought-to-take-away)

</details>

## The idea in one story

Imagine a team that maintains an online payments system. They adopt AI assistants and the results are excellent: twice as many changes delivered, fewer boring tasks, happy customers.

Two years later, three things have happened without anyone deciding them:

- The people who understood the core of the system have left, and nobody replaced that knowledge, because the AI was handling it.
- New employees have never diagnosed a serious failure themselves. They have only watched the AI do it.
- The company has promised its customers the new, faster delivery times. It can only meet them with AI.

Nothing has gone wrong yet. Every dashboard is green. But if the AI makes a subtle mistake, becomes unavailable or gets too expensive, the team may not notice in time, may not know how to fix it, and may not be able to keep its promises.

That accumulated weakness is the debt. As with money, you can carry it for a long time without feeling it, and it tends to become visible at the worst possible moment.

*(This story is invented to explain the concept. For real events, see [the case studies](CASE_STUDIES.md).)*

## What AI Resilience Debt means

Here is the full definition:

> **AI Resilience Debt (ARD)** is the accumulated gap between the capabilities and alternatives an organization **needs** to govern, maintain, recover and evolve its AI-enabled activities within the risk it is willing to accept, and the capabilities and alternatives it **actually keeps** as a consequence of adopting AI.

Put more simply: *what you would need to stay in control, minus what you really have.*

Three parts of that definition deserve a closer look.

- **Capabilities** are what your people and your organization can do: understand a system, diagnose a problem, judge whether an answer is right, make a decision.
- **Alternatives** are the other ways you could keep working: a different AI provider, conventional software, a manual procedure, or a reduced service that covers the essentials.
- **The risk you are willing to accept** depends on the activity. Losing an internal prototype for a week may be acceptable. Losing a hospital's admission system for an hour may not be.

## Depending on AI is not the problem

Every organization depends on things it could not easily replace, such as electricity, banks or cloud services. Depending on AI can be a sensible, deliberate and well-managed decision.

Dependence becomes debt when **one of these two things** is true:

1. There is an important gap that nobody is managing. For example, a critical process has no alternative, and nobody has decided whether that is acceptable.
2. Things are steadily getting worse, to the point of threatening your ability to control the work, continue it or adapt it. For example, each quarter fewer people understand a key system.

It is also important to be fair to AI. Many organizations already had fragile knowledge, missing documentation or a single indispensable expert long before they adopted it. Those older problems should be recorded separately from the changes AI has caused.

## How it differs from similar ideas

You may already know the term *technical debt*: the future cost of quick fixes in software. ARD is related, but looks at something different.

| Concept | What it looks at | What ARD adds |
|---|---|---|
| **Technical debt** [[24](REFERENCES.md#ref-24)] | The quality of the software itself: its code, design and maintenance. | The code can be excellent and the organization still unable to control it. |
| **Cognitive debt** [[3](REFERENCES.md#ref-3)] | How well people share an understanding of the system. | Whether that understanding is being renewed, and whether the business could continue. |
| **Intent debt** [[3](REFERENCES.md#ref-3)] | Whether the reasons behind past decisions have been preserved. | Whether people can still use that judgment in practice, and what happens if they cannot. |
| **Operational risk** | Things that may go wrong, their cost and the controls against them. | The slow loss of capability associated with AI, and what it would cost to restore. |

ARD looks at the whole picture: knowledge, skills, authority, operations, customers, competitive position and money.

**Credit where it is due.** Brent Roose used the term "Artificial Debt" earlier [[31](REFERENCES.md#ref-31)], and cognitive and intent debt are established antecedents [[3](REFERENCES.md#ref-3)]. We do not claim to have invented every idea here. What we propose is a way of bringing them together, following them over time and connecting them to economic decisions.

**What we leave out.** Personal qualities such as empathy or intellectual humility are not "debt" in themselves. They may matter, but they belong here only when they can be linked to a loss of capability and a future risk.

## The ten principles

The goal is positive: **get more value from AI, without losing the ability to keep getting that value tomorrow.**

### 1. Combine people and AI to achieve more

Use AI wherever it increases value, quality, learning or speed. Do not protect a task just because a person has always done it. This manifesto is not a defence of manual work.

### 2. Understand what you own

As a group, you should be able to explain, maintain and change the systems and processes you depend on. Not everyone needs to know everything, but nothing important should be a mystery to everybody.

### 3. Do not let everything hang on one thread

Avoid situations where losing one person, one team or one supplier would stop you. How much backup you need depends on how serious the loss would be.

### 4. Keep learning by doing

A great deal of expertise cannot be written down. People gain it by trying, watching, making mistakes and working next to someone more experienced. If AI takes over all of that work, the learning disappears with it, so protect some of those opportunities on purpose.

### 5. Prepare the next generation

Today's experts will eventually leave. Someone has to be learning now in order to replace them, and becoming an expert takes years. Hiring no juniors saves money today and creates a shortage later.

### 6. Keep the judgment and the power to say "stop"

People need to be able to question an AI result, raise a concern, and halt or undo a decision when necessary. That takes knowledge, but also time, permission and the confidence that speaking up will not be punished.

### 7. Prove that you could continue

Have another way of working for when AI fails or is restricted, and **test it**. A contingency plan that has never been tried is only a hope.

### 8. Watch what you come to depend on, and what others come to expect

When AI makes you faster, customers and managers get used to it. Measure how a change in AI availability would affect productivity, quality, people's motivation and the promises you have made.

### 9. Put the effort where the risk is

A disposable prototype and a critical service do not need the same protection. Distribute work and controls according to importance, benefit and accepted risk, not with the same percentage for everyone.

### 10. Measure over time, and be honest about doubt

One measurement tells you little. Track how the gaps grow and shrink, use that evidence to change decisions, and say openly what you do not know.

## The thought to take away

Keeping the knowledge you have today is not enough. If you are not also renewing it, you are slowly using up a resource that will eventually run out.

**Where to go next:** if you want to see why this matters, read [the case studies](CASE_STUDIES.md). If you want to know how the idea is organized, go to [the framework](FRAMEWORK.md). If a term is unfamiliar, check [the glossary](GLOSSARY.md).

---

[Back to top](#the-manifesto) &nbsp;|&nbsp; Next: [Case studies](CASE_STUDIES.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
