> [🏠 Home](../README.md)
>
> **Understand:** [Manifesto](MANIFESTO.md) · [Case studies](CASE_STUDIES.md) · [Framework](FRAMEWORK.md) · [Glossary](GLOSSARY.md)
>
> **Assess:** [Risk analysis](RISK_ANALYSIS.md) · [Resilience tests](RESILIENCE_TESTING.md) · **Economic model** · [Metrics](METRICS.md)
>
> **Apply:** [90-day playbook](IMPLEMENTATION_PLAYBOOK.md) · [Sharing work](ALLOCATION_OPTIMIZATION.md) · [ARDI index](INDEX_CALIBRATION.md) · [Tools and data](DIAGNOSTIC_TOOLING.md) · [Adoption](ADOPTION.md)
>
> **Look up:** [Standards](STANDARDS_CROSSWALK.md) · [References](REFERENCES.md)

# The economic model

**In short:** protecting your capabilities costs money, and so does losing them. This page helps you compare the two. It uses simple examples with invented figures and introduces the financial vocabulary step by step.

<details>
<summary><b>On this page</b></summary>

- [The debt analogy: principal and interest](#the-debt-analogy-principal-and-interest)
- [Is a protection worth it?](#is-a-protection-worth-it)
- [Four stories with numbers](#four-stories-with-numbers)
- [Beyond the average: what about a really bad year?](#beyond-the-average-what-about-a-really-bad-year)
- [Formulas for your finance team](#formulas-for-your-finance-team)

</details>

> **All the figures on this page are invented.** They show how to reason. They are not forecasts, real cases or promises of savings.

## The debt analogy: principal and interest

If you borrow money, you owe the amount borrowed (the *principal*) and you pay something each month for having it (the *interest*). The same two ideas work here.

- **Principal** is what it would cost today to close your gaps: training people, documenting a system, preparing an alternative. It is the *minimum* realistic extra cost of getting back to where you want to be. It is not necessarily a debt in the accounting sense.
- **Interest** is what the gaps cost you while they remain open: work done twice, slow adaptation, lost efficiency.

*For example:* only one person understands your billing system. Training a second one would cost €20,000. That is the principal. Meanwhile every change waits for that one person, and the delays cost €1,500 a month. That is the interest.

## Is a protection worth it?

Suppose a serious incident might happen in any given year.

- **The chance** of it happening is 10% per year.
- **Without protection,** it would cost €3 million.
- **With protection,** it would cost €0.5 million.
- **The protection** costs €150,000 per year.

**Step 1. What do you avoid losing if it happens?** €3 million − €0.5 million = **€2.5 million**.

**Step 2. What is that worth in an average year?** It happens only one year in ten, so 10% × €2.5 million = **€250,000**.

**Step 3. What is left after paying for it?** €250,000 − €150,000 = **€100,000 per year**, a return of about 67% on what you spend.

### When would it stop being worth it?

You break even when the expected saving equals the cost:

```math
p^* = \frac{150{,}000}{2{,}500{,}000} = 6\%
```

If you believe the yearly chance is above 6%, the protection pays for itself on average. Below that, it does not.

| Chance per year | Average loss avoided | Result after paying for the protection | Return |
|---|---|---|---|
| 2% | €50,000 | −€100,000 | −66.7% |
| 6% | €150,000 | €0 | 0% |
| 10% | €250,000 | €100,000 | 66.7% |
| 20% | €500,000 | €350,000 | 233.3% |

This is helpful because you rarely know the exact probability. It is easier to discuss "is it more or less than 6%?" than "what is it exactly?".

**A warning.** A negative return does not always mean "don't do it". Some losses are unacceptable even if they are unlikely, and some obligations are set by law.

### A second, simpler example

You spend €50,000 a year on controls. In exchange you avoid €35,000 in maintenance, €30,000 in incidents, and €25,000 in recovery and staff turnover. You save €90,000, so €40,000 is left: a return of 80%.

This holds only if the three savings are really different. If part of the "incidents" is also in "maintenance", you are counting it twice. For a process of little importance, the best amount to spend may well be zero.

## Four stories with numbers

Each story compares two imaginary companies. One let its dependence grow without control. The other kept its skills and alternatives. Both can suffer the incident. What changes is **how they recover**.

### 1. The knowledge that walked away

A company with 100 engineers cuts 60 jobs and stops hiring juniors. Some years later, the last five senior people who truly understood certain systems leave. Projects slow down, because first someone has to work out how everything functions.

| In millions of euros | Without control | Managed |
|---|---|---|
| Recovering the knowledge | 1.20 | 0.15 |
| Delays and missed opportunities | 1.80 | 0.25 |
| **Total** | **3.00** | **0.40** |

**What makes the difference (€2.60 million):** shared knowledge, regular practice, documentation that people understand, and substitutes who have been tested. *Related metrics: blocks [B1](metrics/B1.md), [B2](metrics/B2.md) and [B7](metrics/B7.md).*

### 2. The shop that could not open

An online shop installs an update that makes several systems incompatible. One company needs 96 hours to recover, the other four. Each hour closed costs €20,000 in margin.

| In millions of euros | Without control | Managed |
|---|---|---|
| Margin lost while closed | 1.92 | 0.08 |
| Penalties | 0.30 | 0.00 |
| Technical recovery | 0.45 | 0.03 |
| Future margin from customers who leave | 0.80 | 0.02 |
| **Total** | **3.47** | **0.13** |

**What makes the difference (€3.34 million):** being able to find the cause independently, understanding the architecture, being able to undo the change, and having practised. *Related metrics: [B5-01](metrics/B5.md#b5-01), [B5-03](metrics/B5.md#b5-03), [B5-06](metrics/B5.md#b5-06), [B6-04](metrics/B6.md#b6-04), [B6-05](metrics/B6.md#b6-05) and block [B8](metrics/B8.md).*

### 3. The leak nobody saw

A change at a financial technology company opens a security hole. One company takes 45 days to discover it and seven more to contain it. The other takes two days and six hours.

| In millions of euros | Without control | Managed |
|---|---|---|
| Possible penalties | 4.00 | 0.25 |
| Compensation | 2.00 | 0.10 |
| Investigation and recovery | 1.50 | 0.20 |
| Future margin lost through reputation | 5.00 | 0.50 |
| **Total** | **12.50** | **1.05** |

**What makes the difference (€11.45 million):** a shorter crisis that affects fewer people. Good preparation does not guarantee that you will avoid a fine, because that depends on the law and the regulator. Only put a price on reputation if you have evidence, and do not count the same lost customers twice.

### 4. Profitable, but out of cash

A company has revenue of €50 million and €8 million it can use immediately. A crisis forces it to pay €12 million before it can obtain more financing. It is **€4 million short**, even though on paper it is still worth more than it owes.

| In millions of euros | Without control | Managed |
|---|---|---|
| Operational losses | 3.00 | 0.30 |
| Penalties | 2.50 | 0.20 |
| Emergency recovery | 1.50 | 0.25 |
| Compensation | 2.00 | 0.15 |
| Legal and regulatory costs | 3.00 | 0.30 |
| **Total** | **12.00** | **1.20** |

**The lesson:** *when* you have to pay matters as much as how much. A total loss does not tell you by itself whether a company will become insolvent. You need to look at due dates, available cash and financing.

## Beyond the average: what about a really bad year?

Averages hide extremes. A river that is one metre deep *on average* can still drown you. Two options may cost the same in an average year, while one of them could ruin you in a bad one.

These terms help you talk about that:

| Term | In plain words |
|---|---|
| **Expected loss** | What you would lose in an average year. |
| **Tail risk** | The rare but very serious outcomes. |
| **Value at Risk (VaR)** | A threshold. A 95% VaR of €2 million means that in 95 of every 100 cases you lose €2 million or less. It does not tell you how bad the other five are. |
| **Expected Shortfall (ES)** | The average of those worst cases. It answers the question VaR leaves open. |
| **Maximum funding gap** | The lowest point your cash would reach: how much you would need to borrow to get through. |

Running out of cash in a simulation is a warning sign, not the same as legal bankruptcy. That depends on debts, assets, refinancing and the law.

### Simulating possible futures

If the decision is important, you can simulate thousands of possible futures and see what happens in each. This method is called *Monte Carlo*. In outline:

1. **Set the rules:** the period (for example one, three and five years), the currency, and where each figure comes from: your own history or expert estimates.
2. **Generate events:** how often they happen and how serious they are. Remember that one cause can trigger several problems, for example when two services share a supplier.
3. **Update the situation each period:** people join, learn, forget and leave, while commitments grow.
4. **Calculate the money:** losses, benefits and cash at each moment, without counting anything twice.
5. **Repeat many times,** until the results stabilize. Save the settings so that others can reproduce them.
6. **Change the assumptions** and see whether your conclusion survives. Review them with your finance and risk colleagues.

Cash is followed from one period to the next:

```math
C(t) = C(t-1) + \text{receipts} - \text{payments} + \text{available financing}
```

Things worth including: how long and how serious incidents are, growth in demand, staff turnover, training time, the price of AI, the cost of switching, penalties, customers who leave, and financing.

This is a design, not a tool that we supply.

## Formulas for your finance team

You can skip this section unless you need the formal definitions.

| Measure | Formula | In plain words |
|---|---|---|
| **Annual expected loss** | $`\mathbb{E}[L] = \sum_j \lambda_j\,\mathbb{E}[M_j]`$ | How often each event happens, times what it costs on average, all added up. Valid when events are independent and their losses can be added. |
| **Net present value (NPV)** | $`\mathrm{NPV}_x = \sum_t \dfrac{B_t - C_t - \mathbb{E}[L^{\text{res}}_t]}{(1+r)^t}`$ | Benefits minus costs minus remaining expected losses, giving less weight to the distant future. Include the initial investment at $`t = 0`$. |
| **Resilience ROI** | $`\dfrac{\mathrm{PV}_{\text{avoided losses}} + \mathrm{PV}_{\text{incr. opportunity}} - \mathrm{PV}_{\text{add. controls}}}{\mathrm{PV}_{\text{add. controls}}}`$ | What the protections give you, compared with what they cost. |
| **Adjusted AI ROI** | $`\dfrac{\mathrm{PV}_{\text{AI benefits}} - \mathrm{PV}_{\text{AI + resilience costs}} - \mathrm{PV}_{\text{residual losses}}}{\mathrm{PV}_{\text{defined costs or investment}}}`$ | The return on AI, once the cost of using it safely is included. |

*PV* means *present value*: what a future amount is worth today. $`r`$ is the discount rate.

**To compare fairly,** use the same period, quality, scope, demand and accounting criteria for every option. Include all the costs: AI, controls, staff, training, review and what you stop doing. And do not count the same effect twice.

For a multi-year example you could take to a board, see [the investment case](ADOPTION.md#the-investment-case).

---

← Previous: [Resilience tests](RESILIENCE_TESTING.md) &nbsp;|&nbsp; [Back to top](#the-economic-model) &nbsp;|&nbsp; Next: [Metrics](METRICS.md) →

<sub>*The AI Resilience Debt Manifesto* · © 2026 Antonio García · All rights reserved · [License](../LICENSE)</sub>
