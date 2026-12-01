# THE SUBJECT — Stage 1 Workspace & Host Discovery Record

**Status:** PARTIALLY VERIFIED — LOCAL HOST AND OWNER INPUT REQUIRED  
**Review date:** 2026-12-01  
**Repository:** `trainer000001-ctrl/Thebatteries-EmpireOfTheLight`  
**Observed default branch:** `main`  
**Observed main commit:** `14e99e99d96d8d021ae53f91be6baa45df46ef76`  
**Latest verified successful main validation surfaced in this review:** [Workflow run #82](https://github.com/trainer000001-ctrl/Thebatteries-EmpireOfTheLight/actions/runs/46668354800) — SUCCESS on predecessor commit `1360f4dfc0679c05c3a2e39fc9c4d6aeac8ad98f`

## 1. Purpose and evidence boundary

Stage 1 is the gate between the written blueprint and implementation. Its purpose is to inspect the actual development workspace and host, verify real execution capabilities and permissions, choose the first Subject in Focus, compare architecture options, and record the decision before Stage 2.

This record separates:
- **OBSERVED:** directly verified through the GitHub integration in this review.
- **NOT VERIFIED:** not accessible or not tested in this session.
- **OWNER ACTION:** requires access to the actual development workstation or a human decision.

The connected GitHub integration is not the owner's local workstation and must not be represented as the implementation agent host. A successful GitHub Actions run is not proof of agent spawning, local runtime access, or product runtime readiness.

## 2. Repository and delivery facts — OBSERVED

| Item | Evidence | Result |
|---|---|---|
| Repository | GitHub repository metadata | Public repository |
| Default branch | Repository metadata | `main` |
| Main commit | `14e99e99d96d8d021ae53f91be6baa45df46ef76` | Current reviewed baseline after PR #34 |
| Latest verified main validation | Run #82 on predecessor commit `1360f4dfc0679c05c3a2e39fc9c4d6aeac8ad98f` | SUCCESS; does not validate current `main` SHA `14e99e99d96d8d021ae53f91be6baa45df46ef76` |
| Contract follow-ups | PRs #29–#34 | Merged; latest `main` includes versioned knowledge-provenance review lifecycles |
| Phase tracker | Issue #6 | OPEN |
| Readiness tracker | Issue #16 | REOPENED; owner actions pending |
| Main rulesets | Repository rulesets API | Empty array observed |
| Branch metadata | Branch listing | `protected: false` for listed refs |
| Detailed main protection | Branch protection endpoint | HTTP 403; effective rules not readable |

The last three facts mean effective protection for `main` remains unverified and should be treated as not configured until the owner checks GitHub Settings directly. PRs #29–#34 subsequently advanced the blueprint/contract set; they did not change the owner-only Stage 1 or repository-governance requirements. For the current `main` SHA, the connected status and commit-workflow queries returned no result in this review, so exact-SHA CI remains unverified until a new run is observed.

## 3. Connected-tool capability inventory — OBSERVED

The connected GitHub integration in this session successfully exposed the following:

| Capability | Observed availability | Boundary |
|---|---|---|
| Read repository metadata and files | AVAILABLE | GitHub repository only |
| List branches and inspect their head SHAs | AVAILABLE | Does not delete refs |
| Compare branch refs and commits | AVAILABLE | Comparison metadata and changed-file statistics |
| Read PRs, issues, commit metadata and workflow runs | AVAILABLE | Read operations |
| Create branches and update repository files | AVAILABLE | Writes are scoped to exposed GitHub actions |
| Create, comment on and merge PRs | AVAILABLE | Only through explicit GitHub actions |
| Create/update/comment on issues | AVAILABLE | GitHub tracker only |
| Delete branch refs | NOT EXPOSED | No connected action available in this session |
| Create/update repository rulesets | NOT EXPOSED | No connected write action available |
| Read effective branch protection | BLOCKED | API returned HTTP 403 |
| Local terminal / filesystem of owner's workstation | NOT VERIFIED | Not accessible through this GitHub connection |
| Agent host spawn/message/wait/interrupt/status | NOT VERIFIED | No host adapter or host-run evidence observed |
| Real concurrent Agent Runs | NOT VERIFIED | No host capability test or host-generated run IDs |
| Local task tracker / local Git remotes | NOT VERIFIED | GitHub PR/issue operations do not prove local CLI access |
| Scripture provider credentials/API | NOT VERIFIED | No credentials inspected and no live provider integration claimed |

No secret values were requested, read, or written. Availability of a connected tool does not imply authority to use it for unrelated production actions.

## 4. Local workspace and host discovery — OWNER ACTION REQUIRED

The following must be inspected on the actual machine/workspace intended to run THE SUBJECT:

- [ ] Exact repository checkout path and current Git status, including dirty and untracked files.
- [ ] Operating system, shell, installed runtimes, package managers, and relevant versions.
- [ ] Which host launches the coding/agent runtime, its version, and how it loads `AGENTS.md` or `AGENTS-PORTABLE.md`.
- [ ] Actual agent capabilities: spawn, message, wait, interrupt, status, cancellation, child delegation, and host-generated run IDs.
- [ ] Real concurrency limits, queue behavior, timeout behavior, and owner-approved resource limits.
- [ ] Filesystem, terminal, network, sandbox, workspace allowlist, and secret-isolation boundaries.
- [ ] Task tracker and its canonical state transitions.
- [ ] Git provider, authentication mode, remotes, branch permissions, PR workflow, and exact-SHA CI behavior.
- [ ] Research and scripture provider access, current terms, edition metadata, credentials boundary, and rights constraints.
- [ ] Human approval paths for writes, deletion, release, deployment, external communication, and other consequential actions.

Do not paste API keys, passwords, personal access tokens, or private secrets into issues or documentation. Record only the credential mechanism and its permission scope.

## 5. Architecture options — PRELIMINARY

The current architecture blueprint explicitly leaves the application framework, database, agent runtime and deployment platform unselected. ADR-0001 remains the controlling decision until actual workflow and host facts are known. ADR-0002 describes a modular monolith as a starting hypothesis, not a framework mandate.

| Option | Advantages | Risks / conditions | Current disposition |
|---|---|---|---|
| NO-BUILD / integrate existing host | Fastest path if the existing host already provides verified spawn, task, permissions and audit capabilities | Must prove the host fits contracts; avoid hidden coupling | **Test first during Stage 1** |
| Modular monolith with narrow adapters | One deployable unit; clear domain modules; straightforward local testing and migration | Requires a real stack and host choice after discovery | **Preferred fallback if integration is insufficient** |
| Distributed services / microservices | Independent deployment and stronger isolation where justified | Premature operational complexity, identity boundaries, observability and deployment burden | **Defer until measured need** |

### Preliminary recommendation

1. Discover the actual existing host and try an integration-first/no-build path.
2. If a critical capability is missing, prototype only the smallest adapter or module needed for one validated Subject Cycle.
3. Keep the product architecture modular-monolith-first as a hypothesis. Do not select a language/framework/database from trend alone.
4. Do not introduce a queue, vector database, service mesh, microservice split, or ten-worker swarm until a verified workflow demonstrates the need.
5. Begin with `STANDARD` execution. `FULL_BATTERIES_SWARM` remains an explicit, host- and budget-dependent option, never a default.

No new implementation stack decision is made by this report.

## 6. Proposed first Subject in Focus — NOT YET APPROVED

**Candidate:** Repository Integrity Mission — a read-only, evidence-backed review of THE SUBJECT's own canonical repository state and delivery readiness.

This is a proposed low-risk candidate because the repository and its acceptance evidence already exist. It is not an owner selection and does not authorize Stage 2.

### Proposed outcome

Produce one verifiable report that answers:
- What is the canonical main commit and which contracts, registries and schemas are in scope?
- Do local tests, repository validation and exact-SHA CI pass?
- Are PR, issue, branch and ruleset states consistent with the written governance record?
- What material gaps, unknowns and owner decisions remain?
- What is the smallest safe next implementation step?

### Proposed scope and exclusions

**Include:** read-only repository inspection, schema/registry validation, workflow/CI evidence review, branch/PR inventory, documentation consistency, findings and recommendations.

**Exclude:** branch deletion, force push, branch protection/ruleset mutation, production access, secret access, third-party testing, scripture corpus ingestion, provider credential setup, release/deployment, external communication, and any destructive or irreversible action.

### Proposed acceptance criteria

- A versioned Subject Brief identifies owner, objective, scope, exclusions, evidence sources and budget.
- Host capability discovery is backed by observed host evidence, not role templates or assumptions.
- A bounded WorkOrder has an accountable owner, allowed tools, acceptance criteria and evidence requirements.
- If an actual AgentRun occurs, it has a host-generated run identity and observed spawn evidence. A plan, Pack member or mock worker is not an AgentRun.
- Critic findings and independent verification are recorded separately from the builder's claim.
- Applicable Angelic Gate results are evidence-backed; unavailable capabilities are BLOCKED, not PASS.
- The final outcome report lists exact commit SHA, test commands/results, CI run URL, residual risks and owner actions.
- No repository or external state is mutated by this first read-only mission.

### Owner decision required

- [ ] Approve this candidate as the first Subject in Focus, or name a different Subject.
- [ ] Confirm the accountable owner and approved time/resource budget.
- [ ] Confirm the intended development workstation and agent host for discovery.
- [ ] Approve the proposed read-only scope and exclusions.

## 7. Stage 1 exit checklist

Stage 1 may be marked complete only when:

- [ ] The actual local workspace and host are inspected.
- [ ] Required runtime capabilities are tested or marked explicitly unavailable with evidence.
- [ ] Permissions, secrets, concurrency, task tracking, Git and CI are understood.
- [ ] The first Subject in Focus is selected by the human owner.
- [ ] A bounded scope, exclusions, acceptance criteria, owner, and budget are recorded.
- [ ] Build, integrate and no-build paths are compared against observed needs.
- [ ] The architecture decision and reversal conditions are recorded.
- [ ] Protection Preflight is completed proportionately for the selected Subject.
- [ ] The human owner records the Stage 1 decision.

**Current Stage 1 status:** NOT COMPLETE — local host discovery and owner Subject selection remain outstanding.

## 8. Stage 2 boundary

Stage 2 — First Subject Vertical Slice must not begin until:
- Stage 1 exit criteria are met;
- issue #16's repository governance actions are completed or formally dispositioned by the owner;
- `main` protection is active and verified;
- merged branch cleanup is completed or explicitly dispositioned;
- the first Subject and scope receive an explicit human GO decision.

A successful CI workflow, completed documentation PR, closed issue, schema, role template, or proposed architecture is not a substitute for that decision.

## 9. References

- [Implementation Roadmap](04-ROADMAP.md)
- [System Architecture](05-SYSTEM-ARCHITECTURE.md)
- [Local Development & Host Workflow](07-LOCAL-DEVELOPMENT.md)
- [Architecture Decision Records](08-DECISIONS.md)
- [Contract Catalog](16-CONTRACT-CATALOG.md)
- [First Vertical Slice Entry Gate](14-FIRST-VERTICAL-SLICE-ENTRY-GATE.md)
- [Stage 1 host discovery tracker — Issue #26](https://github.com/trainer000001-ctrl/Thebatteries-EmpireOfTheLight/issues/26)
