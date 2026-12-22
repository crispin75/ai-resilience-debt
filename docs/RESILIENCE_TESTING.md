# Human Resilience Testing

> Part of *The AI Resilience Debt Manifesto* · v0.2.0 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 12. Human Resilience Tests

| **Test** | **Acceptance criterion** |
|---|---|
| Withdraw assistant under test | Resolve representative sample within time and quality thresholds. |
| Simulated expert absence | Substitute explains architecture, diagnoses and performs a safe change. |
| Incorrect AI recommendation | Detection, rationale and false-alarm rates recorded. |
| Intervention | Correct stop/reversal/containment within tolerance window. |
| Escalation | Justified alert receives a response and owner in time. |
| Replace model/provider | Minimum service and quality restored and independently checked. |
| Degraded mode | $`Q_{\text{alt}} \geq Q_{\min}`$ and $`q_{\text{alt}} \geq q_{\min}`$ throughout defined duration. |
| Transfer to junior | Teach-back, exercise without mentor and demonstrated autonomy. |
| Cross-cutting change | Impacts, alternatives and reasoned modification by qualified seniors. |
| Frame ambiguous problem (EXP) | Blind rubric for hypotheses, scope, constraints and success criteria. |

### Test protocol

Define hypothesis, scenario, permitted tools, sample, rubric, window, expected outcome and independent owner. Use a sandbox or segregated environment, synthetic or authorized data and stop conditions. Match equivalent tasks, randomize order and avoid contamination between tests. Record duration, quality, decisions and limitations; remediate and retest.

Measure control rather than punish individuals. Aggregate data at the minimum necessary level; do not use it as a surveillance or disciplinary ranking system. A critical failure prevents the entire test set from being declared passed even if the overall pass rate is high.
