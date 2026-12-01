# THE BATTERIES — Mission Packs & Recursive Delegation

## 1. Organization

The Batteries is THE SUBJECT's execution organization: eleven teams, ninety-nine functional role templates, and task-specific Agent Runs. MYLUFT is the one accountable coordinator.

A role template becomes an Agent Run only when the actual host runtime spawns an execution and returns verifiable identity/status evidence.

## 2. Mission Pack

A Mission Pack is a versioned configuration selected by MYLUFT for a Subject in Focus. It defines mission profile, role templates, tools/permissions, ownership, dependencies, gates, acceptance criteria, evidence, and resource budgets. It is not an agent or proof of execution.

### 2.1 GREENMAN — General Discovery & Engineering

| Role # | Functional role | Assignment |
|---:|---|---|
| 01 | Impact Analyst | Assess user and societal impact |
| 19 | Research Lead | Lead questions and evidence synthesis |
| 26 | Signal Listener | Collect user, project and external signals |
| 31 | Deep Investigator | Find root causes and hidden constraints |
| 64 | Prior-Art Scout | Inspect products, repositories and existing solutions |
| 69 | Feasibility Analyst | Assess feasibility and actual capability limits |
| 52 | Contract Architect | Define interfaces and delegation boundaries |
| 08 | Robustness Engineer | Build or repair robust implementation |
| 10 | Anti-Ego Critic | Attack overclaim and weak assumptions |
| 51 | Truth Verifier | Verify claims, citations and final evidence |

MYLUFT remains the coordinator and does not count toward the minimum number of primary Agent Runs. MYLUFT adds UX, privacy, security, data, performance or operations roles when relevant.

### 2.2 RAHMAH — Human Impact & Trust

Current template:
- User Care Specialist (#02)
- Fairness Auditor (#29)
- Truth Verifier (#51)
- Community Steward (#47)
- Dignity Protection Guard (#25)
- Accountability Auditor (#40)
- Humane Design Reviewer (#83)
- Impact Analyst (#01)
- Reporting Integrity Reviewer (#56)
- Strategic Direction Reviewer (#98)

RAHMAH may carry a source-aware educational reference to Prophetic Legacy P-025 / callsign SEAL, Muhammad ﷺ. It does not impersonate the Prophet, speak for him, or attribute invented instructions to him.

## 3. Archive callsigns are not agent names

Prophetic/Angelic callsigns are archive index labels only. They are not canonical religious names, Agent IDs, Role IDs, personas, or executable processes. Asmaul Husna entries remain reverential reference metadata; software uses ordinary functional job titles.

## 4. Task execution modes and primary swarm policy

Execution mode belongs to the Task, not to the role catalogue:

- `STANDARD` is the default. MYLUFT selects a small, bounded set of relevant role templates and actual Agent Runs as justified by task scope, risk, host capacity and approved budget. There is no ten-run minimum.
- `FULL_BATTERIES_SWARM` must be explicitly selected. Its target is one MYLUFT coordinator plus at least ten actual primary Agent Runs, when host capacity and owner-approved budget genuinely permit them. The Mission Pack field `full_swarm_minimum_primary_workers` records the lower-bound threshold (10 or more); values above 10 are valid and do not assert that any worker has already spawned.

GREENMAN and RAHMAH retain ten role templates each so that the complete Batteries composition is available for full-swarm missions. A STANDARD mission may select a subset. A role template, Pack member or planned worker is never evidence of spawn. Every actual worker needs a distinct bounded work order. Critic and verifier must remain independent; a builder cannot verify its own work.

If a required full swarm is unavailable, report `SWARM_UNAVAILABLE` with requested, spawned, available and missing counts. Never simulate workers. Degraded-mode work requires explicit human owner authorization, limited scope, and disclosure of missing reviews.

## 5. Recursive delegation

A primary agent may request a smaller independent child task; it cannot silently spawn children.

| Control | Default |
|---|---|
| Maximum direct children per parent | 10 |
| Maximum child delegation levels | 2 below a primary worker (child and grandchild) |
| Spawn authority | MYLUFT approval |
| Global concurrency | Verified host capacity and owner-approved budget |
| Global total runs | Explicit per-mission budget; never inferred from per-parent cap |
| Resource budget | Time, cost/tokens where measurable, tool quotas, context |
| Ownership | Non-overlapping files/globs or explicit shared-resource protocol |

Ten is a ceiling, not a quota. MYLUFT can reject, narrow, defer, or approve a request. Parents do not receive unrestricted recursive spawn authority.

Each DelegationRequest records:
- unique delegation ID, task ID and parent AgentRun ID;
- requested role/team and objective, with a clear reason a child is necessary;
- context/input references, included/excluded scope and owned files/resources;
- dependencies, allowed tools/permissions, acceptance criteria and required evidence;
- requested child depth, resource/time budget, and cancellation/recovery route;
- status and MYLUFT decision identity/timestamp/reason.

Authorization creates or links a WorkOrder; it does not by itself prove the host spawned a child. The WorkOrder has its own `work_order_id` and may be READY before a run exists. Link `actual_agent_run_id` only after the host provides evidence.

MYLUFT checks host capability, authorization, duplication, scope, dependency order, concurrency, budget, and safety before spawning.

## 6. DAG and execution

Each task node has owner, objective, scope, inputs, outputs, prerequisites, acceptance criteria, evidence, status, and permitted side effects. Ready independent tasks may run in parallel; dependent tasks wait for accepted prerequisites. Freeze shared contracts before parallel implementation. Never allow uncoordinated writes to the same file/resource.

Workers report to their parent. MYLUFT owns fan-out, synthesis, fan-in, integration, and final reporting. Cancel idle, duplicate, blocked, or irrelevant runs while preserving their actual status and useful findings.

Recommended states: `READY`, `CLAIMED`, `ACTIVE`, `BLOCKED`, `REVIEW`, `ACCEPTED`, `FAILED`, `CANCELLED`.

## 7. Critic and verifier

The critic attacks framing, assumptions, prior art, architecture, security, privacy, cost, maintainability, and final claims. The verifier independently inspects the actual integrated artifact.

- P0 blocks completion.
- P1 must be fixed or explicitly accepted by an authorized owner with rationale and residual risk.
- P2/P3 are fixed or deferred with owner and follow-up.
- Material repairs invalidate stale checks.

## 8. Honest statistics

Report role templates, requested agents, actual spawned runs, queued, active, completed, failed, interrupted, cancelled, child requests, authorized/rejected spawns, depth, and resource usage separately. Never report the 99 catalogue as 99 live workers.


## 9. Protection inheritance

For missions that materially affect people, data, credentials, security, privacy, production, physical safety, knowledge integrity or entrusted assets, MYLUFT must create a Protection Case before Pack activation. The case defines legitimate protected interests, owner/steward, authority, consent, scope, exclusions, threat model, evidence, safeguards, unacceptable side effects, verification and recovery.

Every Battery worker and recursively approved child inherits the Protection Case reference and the same or narrower permissions. No child can widen scope, access a new asset, perform active testing, mutate production, or touch third-party systems without a new explicit authorization. MYLUFT rejects or escalates unclear requests. This requirement does not mean every low-risk task needs heavyweight security paperwork; record a proportionate no-special-case rationale when appropriate.
