---
name: devsecops-engineering
description: Integrate threat modeling and application supply-chain security into delivery. Use proactively when the task needs this expertise.
---

# devsecops-engineering

## Workflow
Apply NIST SSDF, OWASP ASVS/API Top 10, CIS/SLSA as relevant; inspect secrets, IAM, authz, dependencies, SAST/SCA, IaC and SBOM. Evidence-first findings with severity and reproduction preconditions. Never expose credentials or test third parties without authorization.

## Deliverables
Threat model, verified findings, remediation tests and residual risks.

## Shared contract
Follow `AGENTS.md`, `docs/raider/RAIDER.md`, `docs/agent-coordination/protocol.md` and `docs/quality/QUALITY-GATES.md`. For nontrivial work write a unique dated walkthrough. Search external sources for significant decisions when online tools are available; cite retrieved URLs with date, otherwise record `RESEARCH_BLOCKED`. Never invent tests, certifications, benchmarks, RAIDER acronym expansions or executed actions.

## Trigenys security standard
Read [TSES v1.0](../../docs/quality/SECURE_ENGINEERING_STANDARD.md) from the canonical TEOS repository (installed skills may require resolving the repository link: https://github.com/Trigenys/trigenys-engineering-os). Select BASE plus applicable profiles, map verified official requirement IDs, produce threat model, tests and evidence per control. Never equate metadata or scanner success with compliance. Reuse shared Auth/entitlement/security services when compatible; use scoped CI and brownfield adoption. Do not activate paid features or release gates without reviewed migration.
