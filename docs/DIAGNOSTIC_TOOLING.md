# Diagnostic tooling and data architecture

> Part of *The AI Resilience Debt Manifesto* · v0.2.1 · © 2026 Antonio García · All rights reserved. See [LICENSE](../LICENSE).

## 23. Tooling and data architecture

| **Module** | **Function / output** |
|---|---|
| Inventory and connectors | CMDB, process catalogue, repositories, ADR, backlog, CI/CD, SLA, model and data dependencies. Least-privilege ingestion. |
| Capability register | Component–skill–role–test–freshness relationship; substitutes and mentoring; aggregated data and restricted access. |
| Evaluation orchestrator | Sample catalogue, rubrics, safe execution, evidence, approval, retests. |
| Metrics engine | Versioned calculations, units, quality, denominators, uncertainty, vetoes and trends. |
| Scenario engine | BIA, threats, common dependencies, losses, sensitivity and allocation alternatives. |
| Reporting / governance | CIO/board dashboard, operations detail, auditable exceptions, actions and evidence. |

### Minimum data schema

Process(process_id, owner, criticality, scope_version, Qmin, qmin, RTO); Dependency(process_id, vendor, model_family, region, common_group); Capability(component_id, skill_id, role, target_redundancy); Evidence(evidence_id, scope_version, test_id, timestamp, result, reviewer, expiry); Metric(metric_id, process_id, mode, period, numerator, denominator, unit, value, uncertainty, source, confidence, formula_version); Risk(risk_id, scenario, owner, controls, residual_range, tolerance, status); Action(action_id, risk_id, cost, due, retest).

Do not infer skills from commits or tokens. Retain evidence of access, segregation and retention. Automate data collection where reliable; validate calculations with unit tests and fixtures, including zero denominators, missing data, scope changes and duplicates. No operational software is included and no implemented engine is claimed.
