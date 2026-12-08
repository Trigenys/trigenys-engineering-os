# APL v0.1 — Working templates

Copy only applicable fields into existing issues/documents; link canonical artifacts rather than duplicating them. Unknowns stay unknown. Keep private customer, credential and financial data out of public repositories. Store restricted evidence in approved locations and link only permitted references.

## A. Release charter and baseline (G0/G1)

- Project/release ID; baseline version; method revision (TEOS commit); owner; delivery lead; acceptance authority:
- Authorized start UTC; business need; target users; outcomes and success metrics:
- Scope in/out; known constraints; existing roadmap and artifacts:
- Profile XS/S/M/L/XL and rationale; criticality; tailoring/exceptions:
- Mandatory requirements and acceptance criteria IDs; acceptance authority/evidence:
- Reuse decisions (Adopt/Adapt/Learn/Build); architecture/qualification gaps:
- Milestones and target date range; estimate basis; capacity; cost cap and tolerances:
- RAID links; release and handover requirements:
- Decision, authority, date, evidence link (G0/G1):

## B. Work package / issue

- ID, release/milestone, outcome, owner, reviewer, dependencies:
- In/out, requirement IDs, testable criteria, evidence expected:
- Design contract/file ownership and existing solution references:
- Estimate: optimistic / likely / pessimistic agent-hours; human minutes; external/CI wait; assumption:
- Research question, budget, stop criterion if applicable:
- Actuals and evidence; issue/PR/CI links; next action/blocker:
- Status: PLANNED / READY / ACTIVE / BLOCKED / IMPLEMENTED / VERIFIED / ACCEPTED (map to existing project states; do not imply a new automated workflow):

## C. RAID / change / gate decision

| ID/type | Description and impact | Owner | Trigger/decision due | Mitigation or action | State / evidence |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Change: old baseline → requested change → impact on cost, time, scope, risks, acceptance → authority/decision/date → approved baseline version (or retain original).

Gate: ID, release, state, date, evidence/criterion IDs, residual risks, exceptions/authority, next action. PENDING/PASSED/FAILED/BLOCKED/N/A (justified). No approval by inference.

## D. Delivery status

- Report date, release/baseline, milestone, gate:
- Mandatory criteria accepted / total; implementation verified / total (distinct); source:
- Critical path and target range; changes to forecast and explanation:
- Effort planned vs observed; human/agent capacity, quota or external constraints:
- Top blockers and risks, owners, deadlines and requested decisions:
- Next unblocked deliverable; evidence and CI/deployment links:

## E. Live observation (one row per work package or milestone)

Use one consistent granularity per analysis; avoid double counting work packages and their parent milestone totals. Collect as work happens; omit private prompt content. Record an explicit UNKNOWN if unavailable. Example fields, not fabricated measurements:

| Field | Value |
| --- | --- |
| observation ID / parent / release | |
| TEOS revision / baseline version / profile / criticality | |
| new or existing project / reuse / stack / model and agent configuration | |
| start UTC / end UTC / outcome (accepted, failed, cancelled, incomplete) | |
| estimated agent-hours (low/likely/high) / estimated human minutes | |
| observed agent active seconds / session elapsed seconds / human minutes | |
| CI wait seconds / other wait seconds / lead time seconds | |
| tokens / cost / currency / cost basis / source / unknowns | |
| rework / requirement coverage / gate status / blockers | |
| evidence links / measurement limitations / next adjustment | |

When agent timing is not observable, record session elapsed only if actually available; never convert text-generation latency or commit timestamps into agent active time. Capture aborted and incomplete work too.

### Lightweight local session measurement

The optional `../scripts/observe_session.py` helper measures monotonic elapsed time of a local command explicitly selected by the operator. Example, from the TEOS checkout: `python skills/project-management/scripts/observe_session.py --project pilot --work-item lot-1 --session session-001 --output observation.json -- python --version`. Use an existing directory outside tracked files for real records. The helper does not install agents, choose commands, call a provider API, capture output/arguments/prompts, or overwrite an observation. It runs only the specified command with inherited terminal and environment. Exit success is process success, not acceptance. A hard interruption may leave an incomplete or unreadable local record: do not reconstruct it as a completed run. On Windows choose a native executable or explicitly approved interpreter; validate compatibility locally.

This produces an optional sanitized observation artifact, not a second planning manifest or a hosted collector. Agent-active time, human effort, tokens and cost are null unless supported by separate verified evidence; process elapsed includes idle/wait and is not imported as effort. Do not sum overlapping sessions as calendar time. Validate any provider-reported actuals and their scope before manual reconciliation in the existing project observation/Studio planning contract. Keep raw logs, prompts, identities and secrets local; publish only authorized aggregate evidence. Do not upload observations automatically. The existing Studio empirical v1 contract accepts PR/commit intervals and bounded capacity fields; it does not yet support session-level observations. Do not silently coerce these records into that schema; review a future compatible mapping with its owners.

## F. Release and project closure (G3/G4)

- Release ID and exact artifact/commit, approved acceptance matrix and applicable quality gates:
- Security/privacy/operational review as applicable; defects accepted by authority:
- Deployment authorization; migration/rollback; deployment/distribution proof; smoke tests:
- Business/user acceptance sign-off and date; operation/support owner; documentation and training:
- Unfinished or deferred scope explicitly accepted and tracked with owners:
- Original vs final schedule, effort and costs (unknown where unobserved):
- Lessons, recommended method changes, follow-up owner; CLOSED / CANCELLED / PARTIAL / BLOCKED:
