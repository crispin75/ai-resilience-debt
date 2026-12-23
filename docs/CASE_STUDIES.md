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

**In short:** three real events show why control and recovery matter, and one worked example shows how the problem could appear in an ordinary office. None of the real events was caused by modern AI. We use them because they make the underlying lesson easy to see.

<details>
<summary><b>On this page</b></summary>

- [Knight Capital, 2012: too fast to stop](#knight-capital-2012-too-fast-to-stop)
- [TSB Bank, 2018: you can outsource the work, not the responsibility](#tsb-bank-2018-you-can-outsource-the-work-not-the-responsibility)
- [USS Yorktown, 1942: prepared before the damage](#uss-yorktown-1942-prepared-before-the-damage)
- [What these cases do and do not prove](#what-these-cases-do-and-do-not-prove)
- [A worked example: the office that writes bids](#a-worked-example-the-office-that-writes-bids)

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

## A worked example: the office that writes bids

This problem is not limited to software. Picture a department that prepares bids to win contracts. **All the figures below are invented** to show how the reasoning works.

### Before and after AI

| | Before AI | With AI | If AI disappears, with skills intact |
|---|---|---|---|
| Bids prepared per year | 400 | 700 | 400 |
| Average technical score | 27 out of 30 | 29 out of 30 | 27 out of 30 |

With AI the office prepares **75% more bids**, and they are slightly better. That is a real success.

### The surprise

Now suppose the AI becomes unavailable. Assume the best case: nobody has forgotten anything, and the team works exactly as well as it did before.

It can still only produce 400 bids. Compared with the 700 the business now counts on, that is a fall of **almost 43%**:

```math
\frac{700 - 400}{700} = 42.86\%
```

So **keeping your old skills does not protect you if your commitments have grown.** The company has hired, planned and made promises for 700.

If skills had also faded and the team could manage only 300 bids, the fall would be about 57%.

### What that could mean in money

To see the size of the effect, assume the following:

- With AI, the office wins 20% of its bids: 20% of 700 is **140 contracts**.
- Without AI, it wins 15%: 15% of 400 is **60 contracts**.
- Each contract leaves an average margin of **€50,000**.

The difference is 80 contracts, or **€4 million of margin per year**. This is not a forecast. A real estimate would need your own history of comparable bids, prices, customers and competitors. Notice too that a drop from 29 to 27 points does not translate directly into a proportional loss of contracts.

### What this office should keep an eye on

| Topic | A useful question |
|---|---|
| **Volume** | How many bids could we really sustain without AI, week after week? |
| **Quality** | If reviewers score bids without knowing how they were made, what difference do they see? |
| **Expectations** | What response times have other departments begun to take for granted? |
| **Competition** | If AI fails, does it fail for everybody or only for us? Who would win the work we cannot do? |
| **Motivation** | How would people feel about returning to tasks they had stopped doing? |

**The lesson:** having kept the skills you had before AI does not guarantee that the business you have built *with* AI could continue.

This growing gap between promises and real capacity is called the *productivity ratchet*. It is explained in [the framework](FRAMEWORK.md#the-productivity-ratchet), and it can be measured with [B4-06](metrics/B4.md#b4-06).

---

← Previous: [Manifesto](MANIFESTO.md) &nbsp;|&nbsp; [Back to top](#case-studies) &nbsp;|&nbsp; Next: [Framework](FRAMEWORK.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
