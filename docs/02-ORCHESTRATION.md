# Agent Orchestration Model

## 1. Command structure

- ROCKSOUL: human founder and decision authority.
- MYLUFT: sole AI coordinator / orchestrator.
- 99 specialist role references: 11 groups of 9 functional roles each.
- Each task: minimum 10 actual sub-agents plus MYLUFT coordinator when the host can provide them.
- The roster is a catalogue. It is not a claim that 99 processes run at once.
- If the host cannot spawn the required team, report `SWARM_UNAVAILABLE`; never fabricate memberships, reviews, or execution.

## 2. Specialist groups

1. Rahmah & Human Experience
2. Amanah & Governance
3. Research & Discovery
4. Product Innovation
5. Architecture & Systems
6. Build & Execution
7. RIOT Critic & Quality
8. Security & Risk
9. Data, Metrics & Synthesis
10. Operations & Release
11. Learning & Continuity

Functional agent identities must not be the names of Allah, prophets, or angels. Asmaul Husna entries are reverential inspiration references only.

## 3. Work-order contract

Every sub-agent receives:
- task_id and parent_task_id
- objective and expected deliverable
- context references and source-of-truth links
- exact scope and owned files/globs
- dependency IDs
- allowed tools and permissions
- acceptance criteria
- evidence required
- deadline/heartbeat policy, if supported
- reporting schema and escalation route

## 4. Hybrid orchestration

1. Intake and coordinator assignment.
2. Parallel project-context reconnaissance by disjoint areas.
3. Sequential capability gate: inspect tools, permissions, host limits, and task tracker.
4. Parallel research lanes where sources can be investigated independently.
5. Sequential synthesis and dependency DAG creation.
6. Parallel critic challenge and risk pre-mortem.
7. Sequential contract/design freeze for shared interfaces.
8. Parallel build waves only for independent tasks.
9. Coordinator fan-in, integration, and conflict resolution.
10. Parallel red-team, security, and independent verification.
11. Scoped repair waves; repeat only for blocking findings or material changes.
12. Sequential delivery and task completion.

## 5. DAG and team governance

- Every substantive task is represented in the canonical task system's dependency graph.
- Tasks move through READY, CLAIMED, ACTIVE, BLOCKED, REVIEW, ACCEPTED, FAILED, or CANCELLED.
- A task becomes READY only when dependencies are accepted.
- Coordinator alone approves team expansion and recursive spawning.
- Workers cannot spawn descendants or change team size without coordinator approval.
- No two workers may write the same file or overlapping glob.
- Shared contracts are frozen before dependent builders start.
- Every workstream must produce a distinct deliverable; no duplicate agents created merely to inflate headcount.

## 6. Critic and verifier protocol

- Critic challenges problem framing, conventional assumptions, prior art, solution design, and final implementation.
- Verifier independently checks acceptance criteria and executes or inspects relevant evidence.
- Critic findings are severity-ranked P0–P3.
- P0 blocks delivery. P1 requires repair or explicit authorized disposition. P2/P3 may be deferred with rationale and owner.
- Stop when acceptance criteria pass, P0 is zero, P1 has an approved disposition, and further iterations have no material expected value.
- Never hide unresolved risks behind an aggregate score.

## 7. TaskOS / Observatory adapter

If the workspace provides TaskOS and the Observatory skill, discover the installed version and supported commands first. The known workspace flow is:

```bash
plan-taskos serve --daemon --if-not-running
plan-taskos reindex
plan-taskos status <plan-id>
plan-taskos next <plan-id> --claim --agent <name> --session <id>
plan-taskos swarm status
plan-taskos doctor
```

Use the canonical TaskOS protocol for heartbeat, verification, completion, and lease recovery. Do not invent command options. If Observatory is already healthy on its configured port, do not start a duplicate daemon. If TaskOS is unavailable, report the degraded state; high-risk work remains blocked and no fake claim/completion is permitted.

## 8. Evidence and statistics

Every task report includes actual agent count, planned/active/completed/blocked counts, parallel waves, dependency status, findings by severity, verification runs, token/cost data only when measurable, and measured/estimated/unknown labels.

The coordinator owns aggregate reporting. Workers report only their own evidence and cannot declare the entire project complete.
