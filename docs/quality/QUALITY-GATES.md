# Quality gates (risk-based)

All nontrivial executable changes require **applicable** tests, never invented test results. Gate order:

0. Static validation: format, lint, typecheck, schema checks.
1. Unit tests: domain logic, boundary values, negative cases, permissions where relevant.
2. Integration tests: database/queue/adapter interactions and transaction behavior.
3. API & contract tests: OpenAPI, response shape, auth/authz, consumers, compatibility.
4. E2E tests: critical user journeys, real assertions and isolated test data.
5. Security and nonfunctional: vulnerability, accessibility, resilience/performance when affected.

## Reporting
Every gate is `PASSED`, `FAILED`, `BLOCKED`, `N/A` (with justification), or `NOT RUN`. Include test command, environment and evidence. Run cheap targeted gates first; do not expend expensive E2E resources when a blocking unit test has already failed. Repeat impacted suites after fixes.

Use the repository's existing frameworks where feasible (Pytest, Vitest/Jest, Node test, Playwright, Pact/Schemathesis, etc.). Never perform production-connected or real-payment tests without authorization.

Trace `requirement → acceptance criterion → test(s) → result`. CI must fail if a mandatory applicable gate fails.

## Security verification
Apply the [Trigenys Secure Engineering Standard](SECURE_ENGINEERING_STANDARD.md), proposed v1.0. Profiles and controls require evidence tied to the artifact, applicability and official IDs verified. Mandatory failures/unknowns block release, not automatically documentation-only PRs. Risk exceptions explicit, scoped and expiring; no security compliance claim from metadata or scanner success. Preserve RAIDER impact-aware CI and budget.

## Database engineering
Apply [TDES v1.0](DATABASE_ENGINEERING_STANDARD.md) (proposed) to persistence changes. Require relevant query catalogue, negative integrity/authorization tests, migration compatibility/recovery evidence, plans and representative performance evidence, native dependency review. Distinguish EXPLAIN from benchmark and backup from restore. Scope CI to actual impact; no new paid service.
