# THE SUBJECT — Orchestration Model

## 1. Command structure

- ROCKSOUL: human founder and accountable decision authority.
- MYLUFT: single AI commander / chief orchestrator; accountable for integration and truthful reporting.
- THE BATTERIES: 11 teams, 99 functional role templates and actual task-specific Agent Runs.
- MOONWITNESS: research, evidence, source and archive capability.
- EMPIRE OF THE LIGHT: mission and governance constitution.
- SUBJECT IN FOCUS: mission target and acceptance outcome.

A role template is not an Agent Run. A Pack is not a running agent. Count actual workers only when host runtime identity and status are observed.

## 2. Teams and Mission Packs

The canonical registry is data/asmaul-husna-role-registry.json. MYLUFT selects a versioned Mission Pack using the Subject Brief, risk, required skills and verified host capability.

- GREENMAN: general discovery, research, feasibility, architecture, engineering, critique and truth verification. Ten-role template: #01, #19, #26, #31, #64, #69, #52, #08, #10, #51.
- RAHMAH: human impact, dignity, fairness, trust, service and accountability. It may carry a source-aware educational reference to Prophetic Legacy P-025 / callsign SEAL, but does not impersonate Prophet Muhammad ﷺ.
- Other Packs require a defined mission, role IDs, dependencies, tools, gates, acceptance criteria and version.

## 3. Task execution modes and swarm policy

Every Task explicitly selects one execution mode:

- `STANDARD` — the default. MYLUFT chooses a bounded number of actual Agent Runs appropriate to scope, risk, dependencies, host capability and owner-approved budget. There is no ten-run minimum.
- `FULL_BATTERIES_SWARM` — an explicit high-parallelism mode. Target one MYLUFT coordinator plus at least ten actual primary Agent Runs when the host genuinely supports them and the owner-approved budget permits them.

GREENMAN and RAHMAH each provide ten reusable role templates. A Pack roster is a capability/assignment catalogue, not a spawn command. A STANDARD task may select only the role templates required for its work; template count never equals actual run count.

Every spawned worker gets a bounded work order, distinct deliverable, owner, dependencies, non-overlapping scope, allowed tools, acceptance criteria and evidence requirements. MYLUFT remains outside the primary worker count.

If a required full swarm cannot be spawned, report `SWARM_UNAVAILABLE` with requested, spawned, available and missing counts. Degraded execution requires explicit human-owner authorization and disclosure of missing reviews. A builder cannot be the sole verifier of their work.

## 4. Recursive delegation

A parent agent may request child delegation; MYLUFT authorizes every child spawn.

| Control | Default |
|---|---|
| Direct child slots per parent | Maximum 10 |
| Child delegation levels | Maximum 2 below primary worker |
| Spawn authority | MYLUFT approval at each spawn |
| Global active runs | Verified host concurrency and approved budget |
| Global total runs | Explicit per-mission budget |
| Resource limits | Time, context, tool quotas and cost/tokens when measurable |

Ten is a ceiling, not a target. Do not spawn ten children automatically. A request includes task IDs, objective, reason, context, scope, ownership, dependencies, allowed tools, acceptance criteria, evidence, remaining depth, budget and cancellation conditions. MYLUFT checks capability, permission, duplication, scope, dependency order, budget and safety.

## 5. DAG and execution

1. Intake and Subject Brief.
2. Project-context reconnaissance.
3. Capability and permission discovery.
4. Relevant research lanes.
5. Evidence synthesis, options and dependency DAG.
6. Critic challenge and premortem.
7. Contract/design freeze.
8. Independent build waves.
9. Coordinator integration.
10. Red-team, security and independent verification.
11. Angelic Gate checkpoints with evidence.
12. Human approval where required.
13. Authorized delivery and exact-SHA CI.
14. Archive outcome and learning.

Dependencies must be acyclic. Ready tasks have accepted prerequisites. No concurrent writes to the same files or mutable resources without explicit ownership control. MYLUFT owns orchestration, integration and final report.

## 6. Angelic Gate assurance

ANGELIC GATE is a software checkpoint framework, not the ten angel records. AG-01 through AG-10 are in data/angelic-gate-registry.json and docs/12-ANGELIC-GATE-ASSURANCE.md. Every checkpoint records PASS, CONDITIONAL, FAIL, BLOCKED or justified NOT_APPLICABLE with evidence and owner. P0 blocks completion; P1 requires repair or authorized risk acceptance.

## 7. Critic and verifier

Critic challenges problem framing, prior art, architecture, security, source integrity, cost, operability and the actual result. Verifier independently checks the integrated artifact. Findings use P0–P3 with evidence, owner and disposition. Resolve disagreement through sources, tests or minimal experiments—not status or majority vote.

## 8. Lifecycle and execution statistics

The canonical state vocabularies and transition guards live in `data/lifecycle-registry.json`; matching JSON Schema enums live in `schemas/`. Do not use one aggregate's states for another aggregate.

| Aggregate | Canonical states |
|---|---|
| Subject | INTAKE, CONTEXT, DISCOVERY, RESEARCH, DECISION, READY, EXECUTING, INTEGRATING, REVIEW, VERIFIED, APPROVAL, DELIVERY, LEARNED, BLOCKED, CANCELLED |
| SubjectBrief | DRAFT, READY, BLOCKED, ACCEPTED, CANCELLED |
| Task / WorkOrder | READY, CLAIMED, ACTIVE, BLOCKED, REVIEW, ACCEPTED, FAILED, CANCELLED |
| AgentRun | QUEUED, ACTIVE, COMPLETED, FAILED, INTERRUPTED, CANCELLED |
| DelegationRequest | REQUESTED, AUTHORIZED, REJECTED, NARROWED, CANCELLED |
| ProtectionCase | DRAFT, INTAKE, AUTHORITY_REVIEW, THREAT_MODEL, MITIGATION_PLANNED, AUTHORIZED, EXECUTING, VERIFYING, PROTECTED, PARTIALLY_PROTECTED, BLOCKED, CLOSED |
| GateEvaluation | PASS, CONDITIONAL, FAIL, BLOCKED, NOT_APPLICABLE |

Protection Preflight is an authorization/assurance activity, not a Subject lifecycle status. For material protection work it must complete before Pack activation or the relevant execution transition.

A Task must carry `subject_id`, `subject_brief_id`, and an explicit `risk_level` (use `UNKNOWN` when it cannot yet be assessed). Before a Task moves from `READY` to `CLAIMED`, MYLUFT/runtime must resolve both references, confirm the SubjectBrief is `ACCEPTED`, and confirm its `subject_id` matches the Task. Draft 2020-12 schema validation checks field presence and shape; it cannot verify the referenced records or cross-record match.

Report role templates, requested runs, actual spawned runs, queued/active/completed/failed/interrupted/cancelled states, child requests and approvals separately. Report delegation depth, resource use when measurable, gate results, evidence and unresolved risks.

## 9. Runtime adapter policy

Use the task tracker, agent host and coordination tools the actual workspace provides. TaskOS/Observatory may be used when installed, authorized and verified, but neither is a universal assumption. Discover CLI versions, schemas and permissions before execution. No prose file creates spawn permissions, tools, services or concurrency.


## 10. Protection Preflight — Protecting What Should Be Protected

Before selecting a Mission Pack for material safety, security, privacy, incident, data, access, production or asset-protection work, MYLUFT creates or updates a Protection Case. Identify the legitimate protected interests, accountable owner/steward, authority/consent/jurisdiction, scope/exclusions, evidence-backed threat model, least-harmful controls, unacceptable side effects, verification plan, recovery path and required human approvals.

The Pack and every child work order inherit the same protected-interest references, allowed scope, prohibited actions and permission limits. A child receives no more authority than its parent has. MYLUFT authorizes each child spawn and checks that the requested action is necessary, proportionate and within the Protection Case.

If authority, consent, ownership, jurisdiction or scope is unclear, pause and escalate. Use passive review, synthetic data or an isolated test environment rather than probing third-party systems. Protection does not authorize retaliation, intrusion, surveillance, coercion, censorship or concealment of misconduct. See `docs/13-PROTECTION-DOCTRINE.md` and `data/protection-principles.json`.
