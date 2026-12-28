> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · **Case studies** · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · [Economic model](ECONOMIC_MODEL.md) · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# Case studies

**In short:** three real events show why control and recovery matter, and one worked example shows how the problem could appear in an ordinary team. None of the real events was caused by modern AI. We use them because they make the underlying lesson easy to see.

<details>
<summary><b>On this page</b></summary>

- [Knight Capital, 2012: too fast to stop](#knight-capital-2012-too-fast-to-stop)
- [TSB Bank, 2018: you can outsource the work, not the responsibility](#tsb-bank-2018-you-can-outsource-the-work-not-the-responsibility)
- [USS Yorktown, 1942: prepared before the damage](#uss-yorktown-1942-prepared-before-the-damage)
- [What these cases do and do not prove](#what-these-cases-do-and-do-not-prove)
- [A worked example: the support team](#a-worked-example-the-support-team)

</details>

## Knight Capital, 2012: too fast to stop

Knight Capital was a US financial firm that used software to buy and sell shares automatically. On 1 August 2012, a faulty software deployment caused the system to misbehave. In about **45 minutes**, the firm lost more than **$460 million**. The US regulator later identified deficiencies in its controls and risk management [[19](REFERENCES.md#ref-19)].

**What it teaches us.** The software acted faster than the organization could react. If you give a machine the ability to act on its own, you also need a way to notice trouble and stop it, and that way has to work at a comparable speed.

**Ask yourself:** if one of our automated systems started doing the wrong thing right now, who would notice, how soon, and could they stop it?

## TSB Bank, 2018: you can outsource the work, not the responsibility

TSB, a British bank, moved its customers to a new technology platform. The migration went badly. It affected every branch and a large share of its **5.2 million customers**. In 2022 the bank was fined **£48.65 million**, on top of **£32.7 million** paid in compensation to customers. Together that is £81.35 million, without counting other costs [[20](REFERENCES.md#ref-20)].

**What it teaches us.** Handing work to a supplier or to an automated system does not hand over the duty to keep the service running. Customers and regulators will still look to you.

**Ask yourself:** which of our essential services depend on someone else's technology, and what would we do if it failed for a week?

## USS Yorktown, 1942: prepared before the damage

The aircraft carrier Yorktown was badly damaged in the Battle of the Coral Sea. Its crew and the repair teams at Pearl Harbor got it ready for combat again in an exceptionally short time, commonly described as about three days. Weeks later, at Midway, it was hit again and temporarily recovered some of its functions, although it finally sank [[21](REFERENCES.md#ref-21)].

**What it teaches us.** That recovery was not improvised. It came from good design, preparation, trained people and practised procedures, all of which existed *before* the emergency. Preparation did not make the ship invincible, but it gave it options.

**Ask yourself:** what have we actually practised, as opposed to only written down?

## What these cases do and do not prove

| Case | The lesson in one sentence |
|---|---|
| Knight Capital | The more a system can do alone, the stronger your ability to control and stop it must be. |
| TSB | Delegating the work does not delegate the responsibility. |
| Yorktown | The ability to recover is built and tested before the crisis. |

Please do not read them as proof that AI Resilience Debt exists. The two business incidents happened before generative AI, and Yorktown is an analogy. They illustrate the kind of weakness we are talking about.

## A worked example: the support team

This problem is not limited to software. Picture the customer support team of an online shop. **All the figures below are invented** to show how the reasoning works.

### Before and after AI

| | Before AI | With AI | If AI disappears, with skills intact |
|---|---|---|---|
| Customer questions resolved per day | 400 | 700 | 400 |
| Resolved at the first attempt | 84% | 88% | 84% |

With AI the team resolves **75% more questions**, and it does so slightly better. That is a real success. The shop grows, sells to more customers and promises an answer within 24 hours. Now 700 questions arrive every day.

### The surprise

Suppose the AI becomes unavailable. Assume the best case: nobody has forgotten anything, and the team works exactly as well as it did before.

It can still only resolve 400 questions a day. Compared with the 700 the business now needs, that is a fall of **almost 43%**:

```math
\frac{700 - 400}{700} = 42.86\%
```

So **keeping your old skills does not protect you if your commitments have grown.** The shop has hired, sold and made promises for 700.

If skills had also faded and the team could manage only 300 questions, the fall would be about 57%.

### The queue keeps growing

Every day without AI, 300 customers are left without an answer. After five working days, **1,500 questions are waiting**. That is almost four days of work for the team, without counting the new ones.

And when the AI comes back, the problem does not disappear. The team can again resolve 700 questions a day, but 700 new ones keep arriving. Without extra help, or a quieter period, **the queue never shrinks**.

### What that could mean in money

To see the size of the effect, assume the following:

- Of the 1,500 customers who are waiting, 10% leave: **150 customers**.
- Each customer leaves an average margin of **€200 per year**.

That is **€30,000 of margin per year** lost through one week without AI, before counting overtime, refunds or damage to the shop's reputation. This is not a forecast. A real estimate would need your own history of delays, complaints and customers who left.

### What this team should keep an eye on

| Topic | A useful question |
|---|---|
| **Volume** | How many questions could we really resolve without AI, week after week? |
| **Priorities** | If we cannot answer everyone, who goes first? Has anyone decided? |
| **Quality** | If reviewers score answers without knowing who wrote them, what difference do they see? |
| **Expectations** | What response time do our customers now take for granted? |
| **Competition** | If AI fails, does it fail for everybody or only for us? Where would our customers go? |
| **Motivation** | How would people feel about returning to tasks they had stopped doing? |

**The lesson:** having kept the skills you had before AI does not guarantee that the business you have built *with* AI could continue.

This growing gap between promises and real capacity is called the *productivity ratchet*. It is explained in [the framework](FRAMEWORK.md#the-productivity-ratchet), and it can be measured with [B4-06](metrics/B4.md#b4-06).

---

← Previous: [Manifesto](MANIFESTO.md) &nbsp;|&nbsp; [Back to top](#case-studies) &nbsp;|&nbsp; Next: [Framework](FRAMEWORK.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
