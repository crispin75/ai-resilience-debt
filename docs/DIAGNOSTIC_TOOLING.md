> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · **Tools and data** · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Tools and data

**In short:** you can start with a spreadsheet. If you grow beyond it, this page describes the parts a tool would need and the information it should store. It is a design: **this repository does not include any software.**

<details>
<summary><b>On this page</b></summary>

- [Start small](#start-small)
- [The six parts of a complete tool](#the-six-parts-of-a-complete-tool)
- [What information to store](#what-information-to-store)
- [Four recommendations](#four-recommendations)

</details>

## Start small

For a first pilot, four simple lists are enough:

1. **What we have:** the important processes, who is responsible and what they depend on.
2. **Who knows what:** which people can handle each part, and how that was checked.
3. **What worries us:** the risks and gaps.
4. **What we are doing about it:** actions, responsible people and dates.

Move to something more sophisticated when the lists become hard to maintain, not before.

## The six parts of a complete tool

| Part | What it does | What it might connect to |
|---|---|---|
| **Inventory** | Knows which processes and systems you have and what they depend on. | Asset lists, code repositories, decision records, pending work, service agreements, AI models. |
| **Capability register** | Knows who can do what, how recently it was shown, who could substitute and who is mentoring. | Test results. It should show grouped data and limit who can see it. |
| **Test organizer** | Prepares exercises, stores the scoring guides and evidence, and schedules repeats. | Safe test environments. |
| **Metrics calculator** | Calculates the metrics and shows trends, doubts and critical vetoes. | All of the above. |
| **Scenario simulator** | Answers "what if…?" about failures, costs and different ways of sharing work. | The impact analysis and economic data. |
| **Reports** | Shows each person what they need: an overview for management, details for operations. | Exceptions, actions and evidence that can be audited. |

Give the tool only the access it strictly needs.

## What information to store

If you are going to build a database, this is a minimum starting point.

| Table | What it represents | Fields |
|---|---|---|
| **Process** | An important activity and its minimum requirements | `process_id`, `owner`, `criticality`, `scope_version`, `Qmin`, `qmin`, `RTO` |
| **Dependency** | What the process relies on | `process_id`, `vendor`, `model_family`, `region`, `common_group` |
| **Capability** | A skill needed for a component | `component_id`, `skill_id`, `role`, `target_redundancy` |
| **Evidence** | Proof that someone can do something | `evidence_id`, `scope_version`, `test_id`, `timestamp`, `result`, `reviewer`, `expiry` |
| **Metric** | A measurement and how it was obtained | `metric_id`, `process_id`, `mode`, `period`, `numerator`, `denominator`, `unit`, `value`, `uncertainty`, `source`, `confidence`, `formula_version` |
| **Risk** | Something that worries you | `risk_id`, `scenario`, `owner`, `controls`, `residual_range`, `tolerance`, `status` |
| **Action** | What you will do about it | `action_id`, `risk_id`, `cost`, `due`, `retest` |

Some fields that may surprise you:

- **`common_group`** links things that could fail together, such as two providers that use the same underlying model.
- **`expiry`** is there because evidence goes out of date.
- **`scope_version`** records which version of the system someone was tested on.
- **`formula_version`** lets you know whether a figure changed because reality changed or because you now calculate it differently.

## Four recommendations

**Do not guess skills from activity.** The number of code changes, messages or AI queries does not show what a person knows. Someone may make a hundred changes without understanding the system.

**Protect the information.** You will be storing data about people. Decide who can see it and how long you keep it, and be able to show that this is respected.

**Automate only what is reliable.** An automatic figure that is wrong does more harm than a manual one, because nobody questions it.

**Test the calculations too.** Pay attention to the awkward cases: a division by zero, missing data, duplicates or a system whose scope has changed.

---

← Previous: [ARDI index](INDEX_CALIBRATION.md) &nbsp;|&nbsp; [Back to top](#tools-and-data) &nbsp;|&nbsp; Next: [Adoption](ADOPTION.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
