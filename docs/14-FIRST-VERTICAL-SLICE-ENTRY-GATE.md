# THE SUBJECT — First Vertical Slice Entry Gate

## Status

**Readiness assessment: NO-GO — OWNER ACTION REQUIRED**

This is an evidence-based readiness assessment, not a decision made on behalf of ROCKSOUL. No Stage 2 implementation may begin until the human owner records an explicit GO decision for a defined Subject in Focus.

**Reviewed against main:** `356c659814d09c2f8b8821e514d48910e6942071`  
**Review date:** 2026-11-30

## 1. Purpose and boundary

This document is the entry gate between the blueprint/contract closure phase and Stage 2 — First Subject Vertical Slice.

It does not authorize a runtime, production deployment, agent spawning, third-party testing, production mutation, or scripture-provider integration. Stage 1 workspace and host discovery remains mandatory before Stage 2.

The human owner retains final authority. A green CI badge, completed issue, score, Pack template, or written checklist cannot substitute for the owner's decision.

## 2. Blueprint closure evidence

The following workstreams are closed in GitHub:

| Workstream | Issue | Delivery | Verification |
|---|---:|---|---|
| W01 — Validator and schema validation | #7 | PR #17 | 15 tests; 663/663 checks |
| W02 — Cross-registry integrity | #8 | PR #17 | Same CI run as W01 |
| W03 — Protection Case contract | #9 | PR #18 | 21 tests; 695/695 checks |
| W04 — Angelic Gate contract | #10 | PR #18 | Same CI run as W03 |
| W05 — Explicit swarm mode | #11 | PR #19 | 24 tests; 705/705 checks |
| W06 — AgentRun, DelegationRequest, WorkOrder | #12 | PR #20 | 27 tests; 713/713 checks |
| W07 — Subject/Task lifecycle and evidence records | #13 | PR #21 | 31 tests; 913/913 checks |
| W08 — Charter and Roadmap alignment | #14 | PR #22 | 32 tests; 919/919 checks |
| W09 — Asmaul Husna provenance and orthography | #15 | PR #23 | 35 tests; 929/929 checks |

PR #20, #21 and #22 were already merged into `main` when this gate was prepared; their merged state and successful CI runs were independently checked. Do not attribute those three PRs to the author of this document.

All seven PRs above are merged. At the time this gate was prepared, there were no open pull requests. The phase controller #6 and this readiness issue #16 remain open.

## 3. Repository governance — current evidence and limitations

### 3.1 What was observed

- The last branch-protection audit snapshot (2026-11-30) reported `protected: false` for the listed branches.
- The Rulesets listing returned an empty result in that audit.
- The detailed branch-protection request returned HTTP 403, so the effective rule configuration could not be fully inspected.
- The current connected GitHub actions can list branch names and inspect pull requests, but do not expose actions to read/write repository rulesets, edit branch protection, or delete branch refs.
- The current branch listing still contains head branches for merged PRs #17–#23. Those branches are identified below as cleanup candidates, not deleted branches.

**Conclusion:** effective protection for `main` is **not verified**. Do not describe `main` as protected until a repository owner checks and records the active settings.

### 3.2 Required owner action for `main`

In GitHub, navigate to **Repository → Settings → Rules → Rulesets**, create a branch ruleset targeting `main`, and set enforcement to Active. GitHub's documented rules include pull-request requirements, status checks, force-push blocking, and deletion restrictions. See:

- [Creating rulesets for a repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)
- [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)

Recommended rules for this repository:

1. Require a pull request before merging into `main`.
2. Require the Blueprint validation workflow's `validate` status check to pass on the exact proposed commit. Confirm the exact check name shown in the repository UI before saving the ruleset.
3. Block force pushes.
4. Restrict branch deletion.
5. Restrict bypass permissions to the smallest necessary administrator/owner set; do not configure broad bypass.
6. Require one independent approval when another authorized reviewer is available. If the repository is operated by a solo maintainer, do not invent a reviewer: keep PR and required CI enforcement, and record a manual owner self-review with rationale and evidence.

After saving, the owner must revisit the ruleset page and verify it is Active and targets `main`. Record the ruleset name, enforcement state, target branch, required check name, review rule, bypass actors, and verification date in this document or a linked governance record.

### 3.3 Merged branch cleanup candidates

The branch listing still contains these head branches whose associated PRs are confirmed merged:

| Branch | Merged PR | Merge commit |
|---|---:|---|
| `fix/blueprint-validator-registry-integrity` | #17 | `84a47db38750062ce598f3fa42ba3e19eb169819` |
| `fix/protection-and-gate-evaluation-contracts` | #18 | `f87f68c28c35c938d04f79fe178b2e5b101b5f9a` |
| `feat/explicit-batteries-execution-mode` | #19 | `dda117929c30e140d52ec8e1c15dfa727c14de6d` |
| `feat/agent-run-delegation-workorder-contracts` | #20 | `9c00c957648348c7f325b751b5ce36e7917e6c31` |
| `feat/subject-task-lifecycle-evidence-contracts` | #21 | `25020adcd0dcf19811c63d7e3cb810119908ad5a` |
| `docs/charter-roadmap-alignment` | #22 | `5e52b434ee2367cdafdaf6def0b261945d1f846a` |
| `feat/asmaul-husna-provenance` | #23 | `356c659814d09c2f8b8821e514d48910e6942071` |

These are eligible for deletion only after the owner confirms there is no local work, dependent automation, or reuse requirement. No branch was deleted during this phase because the connected GitHub actions do not expose branch deletion. Other legacy branches in the current listing were not conclusively mapped to merged PRs and must be reviewed individually rather than assumed stale.

## 4. First Vertical Slice GO / NO-GO checklist

All items below must be checked with evidence before Stage 2:

### Blueprint and repository
- [ ] Issues #7–#15 remain closed or have an explicit owner-approved disposition.
- [ ] No unresolved P0/P1 finding blocks the chosen Subject.
- [ ] Required schemas, regression tests, and repository validator pass on the exact `main` commit selected for Stage 2.
- [ ] The effective `main` ruleset/branch protection is verified Active, including required PR and CI rules, force-push blocking, and deletion restrictions.
- [ ] Merged branch cleanup candidates have been reviewed; any deletion is owner-authorized and evidence-based.
- [ ] Portable and repository-specific instruction hierarchy remains aligned.

### Stage 1 — actual workspace and host discovery
- [ ] The actual development workspace, repository, host, and instructions have been inspected.
- [ ] Actual agent-spawn capability, run identity, concurrency, task tracker, tool permissions, Git, and CI have been tested or explicitly recorded as unavailable.
- [ ] No provider, agent host, permission, or runtime capability is assumed from a blueprint or Pack template.
- [ ] The execution mode is selected explicitly: `STANDARD` by default, or `FULL_BATTERIES_SWARM` only when required and genuinely supported.
- [ ] Any degraded mode has explicit human-owner authorization and clearly records missing workers/reviews.

### Subject in Focus
- [ ] The human owner has named the first Subject in Focus.
- [ ] The desired outcome and non-goals are explicit.
- [ ] Scope, exclusions, dependencies, accountable owner, risk level, and acceptance criteria are measurable.
- [ ] Protected interests, authority/consent, required Protection Case, prohibited side effects, verification, and recovery are defined proportionately.
- [ ] Resource/time/tool budgets and evidence requirements are recorded.
- [ ] Required critic, independent verifier, Angelic Gate checkpoints, and human approvals are identified.

### Human owner decision
- [ ] ROCKSOUL / the human owner has reviewed the complete evidence package.
- [ ] The owner records **GO** or **NO-GO**, with decision date, selected Subject, scope/version, rationale, accepted residual risks, and conditions.
- [ ] A GO applies only to the named Subject and approved scope; a material change requires a new review.

## 5. Decision record

**Current state:** `NO-GO — OWNER ACTION REQUIRED`

**Why:** repository protection is not verified through the connected GitHub access; owner review of merged branch cleanup candidates remains outstanding; no first Subject in Focus or human GO decision has been recorded in this repository.

The state may change only through an updated evidence record and an explicit human-owner decision. This document deliberately does not sign a GO on the owner's behalf.

| Field | Owner record |
|---|---|
| First Subject in Focus | Pending |
| Approved scope/version | Pending |
| Ruleset name and Active status | Pending owner verification |
| Required status check | Pending owner verification |
| Branch cleanup review | Pending owner review |
| Decision | NO-GO — OWNER ACTION REQUIRED |
| Decision owner | Pending |
| Decision date | Pending |
| Rationale / conditions | Pending |

## 6. Phase boundary

Closing the blueprint phase does not automatically start Stage 2. Until the owner records GO and the required repository controls are verified, the project remains at the entry gate. No application runtime, production protection automation, agent-host integration, or First Vertical Slice is claimed as implemented by this document.
