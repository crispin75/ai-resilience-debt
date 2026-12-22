# Allocation optimization

> Part of *The AI Resilience Debt Manifesto* · v0.2.1 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 22. Allocation optimization

Decision variables by stratum $`s`$ and period $`t`$: $`x_{s,t}`$ = human-led share; $`a_{s,t}`$ = AI-led share; $`g_{s,t}`$ = guided learning; $`h_t`$ = mentoring capacity; $`v_t`$ = review capacity; $`z_t`$ = investment in alternatives. Classify mutually exclusive modes: $`x_{s,t} + a_{s,t} + g_{s,t} = 1`$. Independent testing is planned separately.

Objective:

```math
\max_{x,a,g,h,v,z}\; \sum_t \frac{\mathbb{E}\big[\text{benefits}(x,a,g,h,v,z) - \text{costs} - \text{residual losses}\big]}{(1+r)^t}
```

 Do not merely maximize generated lines or minimize payroll. Response functions must be estimated with tests and operational data; include learning, skill decay, review and recovery-time effects.

### Candidate constraints

- Human coverage per critical component $`\geq`$ target and redundancy $`n_i \geq n_{i,\min}`$.

- Learning experiences and mentoring ≥ minima by role and domain; projected seniors ≥ future need.

- Competent validation workload ≤ available capacity; intervention and escalation authority demonstrated.

- $`Q_{\text{alt}} \geq Q_{\min}`$, $`q_{\text{alt}} \geq q_{\min}`$, $`\text{recovery} \leq \mathrm{RTO}`$; residual and tail risks within tolerance.

- Staffing capacity, costs and budget, task dependencies, regulatory and contractual requirements.

### Initial algorithm without statistical calibration

1) Block additional automation where a critical veto exists. 2) Rank gaps by impact, urgency and learning opportunity. 3) Reserve scarce, high-value practice with mentors. 4) Increase automation in strata demonstrating control and value. 5) Repeat after tests and quarterly review. 6) When sufficient evidence exists, try linear/integer programming or robust scenario optimization; retain human decision-making and explanation.

*The optimum is a recommendation under assumptions, not a universal value or production-ready formula. It may recommend nearly complete automation for noncritical processes.*
