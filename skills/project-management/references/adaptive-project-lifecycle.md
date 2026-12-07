# TEOS Adaptive Project Lifecycle (APL) — v0.1 pilot

Status: PROVISIONAL — use on live projects, calibrate from actual delivery. This is a TEOS operating method, not PM²/PMI certification, a new RAIDER authority, or a hosted scheduler.

## 1. Operating contract

The objective is an accepted release and an operational handover, not activity or a green CI badge. Apply to a new product, an existing product, a release, a migration or research work. Use the existing RAIDER canonical contract, quality gates, agent coordination and AppFactory automation. Product-specific and stricter regulatory requirements prevail. Never bypass approvals or weaken security to meet a date.

Authority: the accountable human product owner approves value, scope, budget, tolerance and acceptance; the delivery owner manages the baseline, risks, forecast and sequencing; engineering owners design and deliver work packages; an independent reviewer validates evidence for material risks. A small project may combine roles but an agent cannot invent approval or independently certify its own high-risk work. AppFactory owns provisioning/CI/reconciliation, GitHub Issues/Projects and versioned product artifacts own delivery facts, Studio/Eli may consume them without becoming a conflicting source of truth. TEOS owns reusable methodology and skills. No additional service required.

## 2. Intake and tailoring

Record goal, target users, current state, release boundaries (in/out), measurable outcomes and acceptance authority. For brownfield work, map existing roadmaps, tests, decisions, dependencies, and live deployment; link rather than rewrite. Preserve existing issue identifiers. Identify reused services, licenses, and known constraints using Adopt / Adapt / Learn / Build.

Rate scope, integration, domain complexity, novelty, safety/security/regulatory impact, operational constraints separately as low/medium/high; record evidence and unknowns. Select a profile with justification; high criticality invokes applicable advanced gates even for a tiny change. Size is NOT an estimate based on lines of code.

| Profile | Typical work | Minimum management depth |
| --- | --- | --- |
| XS | Single-purpose script/site or small isolated change | One brief + ordered checklist + evidence + handover |
| S | Small application or bounded module | Brief, backlog, estimates, risks, test and release plan |
| M | Multi-feature commercial application | Baseline, dependency graph, architecture/ADR, milestone and acceptance matrix, operational readiness |
| L | Large platform / many teams or integrations | Incremental release plan, explicit interface/ownership contracts, independent verification, transition plan |
| XL | Novel technology or major research uncertainty | L controls where applicable; bounded hypothesis experiments and separate feasibility/implementation forecasts |

Do not add documents solely for ceremony: a single issue or existing document can hold several required fields. All applicable gates are retained; N/A requires a reason. Reassess tailoring upon material changes.

## 3. Lifecycle: five decision gates, not fifteen serial work queues

| Gate | Objective | Minimum evidence / exit |
| --- | --- | --- |
| G0 — Authorize | Decide if the project is worth doing | Goal, owner, users, value, assumptions, initial size, constraints, scope and explicit go/no-go |
| G1 — Baseline | Make the release executable | Requirements IDs, acceptance criteria, release boundary, risk register, work packages, dependency graph, effort/forecast, owners and approved baseline |
| G2 — Ready to build | Establish feasible and safe delivery | Applicable ADRs, domain/data/UX/interface designs, reuse analysis, risk-critical POC evidence, test strategy; unresolved material uncertainty remains a blocker |
| G3 — Ready to release | Establish delivery evidence | Traceability, applicable tests and exact revision CI, acceptance evidence, defects triaged, deployment/migration/rollback and operational readiness plans, release authorization |
| G4 — Accepted and closed | Prove release is usable and ownership transferred | Actual deployment/distribution proof as applicable, smoke and acceptance evidence, human acceptance, residual work transferred, documentation/support owner, actual effort/cost or unknowns, lessons and closure decision |

These gates apply at release level; work packages can iterate design/build/test in parallel when dependencies and ownership permit. Do not start implementation on an unresolved blocking design; allow independent scoped work. Do not call all gates passed from a merged PR. If an external acceptance or deployment is missing, report READY / BLOCKED / PARTIAL, never CLOSED. Projects with multiple releases repeat G1–G4 on each approved release; closing a release is not automatically closing the portfolio or product maintenance.

G0 and G1 scope/commitment approvals and G3/G4 production/acceptance authorizations must be from the named human/authorized maintainer; G2 may be delegated within explicitly recorded limits. Routine low-risk work inside an approved baseline need not trigger extra meetings. Record gate state (PENDING/PASSED/FAILED/BLOCKED/N/A), date, authority, scope, evidence and exceptions. Never infer approval from silence; a mandatory gate cannot be marked N/A to bypass it.

## 4. Work breakdown and execution loop

1. Reconcile current facts (open issues, PRs, CI, existing deliverables, dependencies and prior failure memory). Distinguish planned, implemented, tested, deployed and accepted.
2. Select the next unblocked release-critical deliverable, not arbitrary new research. Each issue records ID, milestone, owner, scope, dependencies, testable acceptance criteria, estimate/range and evidence links. Detect cycles, unknown owners and missing prerequisites. Split large or ambiguous packages into independently verifiable outcomes.
3. Before work, check existing solutions and relevant dated sources; timebox uncertainty. Record contract and disjoint file ownership before parallel execution. Use appropriate existing TEOS skills rather than inventing agent roles.
4. Implement the smallest complete increment; run applicable tests from cheap to expensive; review and reconcile actual issue/PR/CI state using existing AppFactory mechanisms. Reopen or record discrepancies; do not close from claim alone.
5. Update forecast, risk, actuals and remaining work; continue the next unblocked package while CI runs if scopes do not overlap. If blocked, record why, owner, action and decision deadline; do independent work, not artificial progress.
6. Stop when release exit is satisfied. Put optional enhancements into a later release backlog, not the current gate.

Research: begin with decision, hypothesis, evidence required, time/cost cap and stop criterion. End when the decision is supported, contradicted or budget is reached; record PASS/FAIL/INCONCLUSIVE. At cap choose Adopt/Adapt/Build/Defer or request an explicit extension for a release-blocking uncertainty. Do not repeatedly split a completed study. For XL use separately authorized experimental increments, not an unlimited research phase.

## 5. Control plane throughout the project

At baseline and whenever actual evidence changes, maintain:
- scope baseline with version, change log and decision owner; new requirements require impact assessment (scope, time, cost, risk, acceptance) and approval before inclusion;
- milestones and dependency DAG (finish/start relationships and external waits), resource capacity, critical path and bottlenecks; sequence work based on actual availability and shared file ownership, not the number of agents advertised;
- RAID register (risks, assumptions, issues, dependencies) with probability/impact where justified, owner, trigger, mitigation, contingency and next decision date;
- resource/financial budget, quotas, paid operation authority, costs actually measured, and release forecast;
- requirement-to-criterion-to-test-to-result traceability, independent review for high-risk changes, operational and product quality evidence.

Escalate any forecast exceeding approved tolerance, budget/usage cap, critical blocker, failed mandatory gate or requested scope change. Until explicit disposition, keep baseline unchanged and do permitted independent work. Default pilot tolerances (owner may tailor before baseline): effort +20%, forecast +20% or any missed contractual deadline, cost never above approved cap, zero known unaccepted critical defects. These are policy defaults, not statistically calibrated thresholds. If no approved limits exist, ask the owner before committing resources or dates.

Report on significant delivery/forecast changes, at agreed cadence and before a gate: release target, accepted vs total mandatory criteria (baseline version; do not conflate with percent effort), current critical path, blockers, next deliverable, estimate vs actual, decision requests. Use actual CI/deployment links. No percentage based on commits, lines, or self-reported task completion.

## 6. Estimation and live calibration

Use bottom-up work packages with optimistic/most likely/pessimistic agent-hour ranges and separate human minutes, external waits and test/CI time. Estimate discovery, design, implementation, review, rework, QA, deployment and acceptance, not only code. Unknowns require explicit bounded discovery and revision; no fabricated dates.

Working definitions:
- agent active seconds: measured non-overlapping intervals per agent of actual execution, including agent-managed tool use; aggregate across distinct agents, count overlapping agents independently; exclude waiting for human/CI/quota when no agent works, track separately; label telemetry source and uncertainty. If only session elapsed time is observable, record that separately; do not infer active seconds from commits or text.
- human active minutes: actual review/implementation/decision time where recorded; external/CI wait and total lead time separate; categories may overlap across resources and must not be added as calendar time.
- cost/tokens: observed provider/tool records, currency and cost basis; unknown is null/unknown, not zero. Subscription allocation is optional and labeled.
- lead time: authorized start to accepted closure, with defined UTC timestamps; failed or incomplete runs remain open or censored.

Forecast: sum effort ranges for an initial budget. Compute calendar schedule from dependencies, available agents/humans, serial decisions, CI/external waits and contingencies. Critical-path lower bound and total effort / capacity are lower bounds, not delivery commitments; resource-constrained plan can be longer. Use planned workday assumptions and explicit confidence basis. Do not claim P50/P90 until calibrated on adequate comparable real observations. Reestimate remaining work, preserve original baseline and reason for each change. No default project-size duration is a promise.

At each milestone and closure capture the observation template, with timestamps, scope/version, method version, profile, model/config (if observable), reuse, planned range, actuals, outcome, blockers, rework and evidence. Compare observed vs baseline, including failed, cancelled and incomplete items. Separate greenfield/brownfield, different stacks/models, and complexity. Do not claim causation from uncontrolled pilots; refine ranges from comparable data and record sample size and limitations.

## 7. Definition of done and closure

An implementation issue is done only when all approved criteria have verifiable evidence and applicable gates pass; AppFactory reconciliation is implementation status only. A release is done when G4 passes. A project is closed when the owner accepts the agreed final release, the handover and support ownership are recorded, outstanding items are accepted/deferred with owners, and actuals/lessons are recorded. Cancelled is distinct from closed-as-delivered. Unmet mandatory criteria require authorized change or remediation; no silent descope or fabricated evidence.

## 8. Adoption on live projects

Start with the current release and existing artifacts, without halting development. Record what can be verified now, mark missing evidence as UNKNOWN/PENDING, then select the next release-critical outcome. Do not retroactively invent historic effort or duplicate existing roadmaps. Use the [working templates](templates.md) in an issue or repository document, pin TEOS method revision, then report measurements as work happens. Review after each milestone, simplify redundant ceremony, and submit evidence-driven improvements to TEOS. For global installs this reference travels with the existing project-management skill; no new skill, runtime, paid API, or runner is needed.

## References and provenance (checked 2026-12-07)

- European Commission PM²: https://pm2.europa.eu/pm2-methodologies_en — governance, full project lifecycle; https://pm2.europa.eu/pm2-artefacts_en — proportionate planning/control/closure artifacts.
- AWS AI-DLC: https://awslabs.github.io/aidlc-workflows/guide/04-phases-and-stages/ — adaptive stages, dependency-aware work and human checkpoints; TEOS adopts concepts, not the AWS stack or execution harness.
- RAIDER and the repository's existing quality-gate and coordination contracts remain authoritative within their scope. No external framework compliance or productivity claim is made.
