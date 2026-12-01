# THE SUBJECT — First Vertical Slice Entry Gate

## Status

**Readiness assessment: NO-GO — OWNER ACTION REQUIRED**

This is an evidence-based readiness assessment, not a decision made on behalf of ROCKSOUL. No Stage 2 implementation may begin until the human owner records an explicit GO decision for a defined Subject in Focus.

**Reviewed against main:** `58a593f10d2d913a230261e2c018fecd07026e94`  
**Review date:** 2026-12-01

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
| W10 — First Vertical Slice readiness gate | #16 | PR #24 | 36 tests; 936/936 checks |

PR #20, #21 and #22 were already merged into `main` when the earlier gate was prepared; their merged state and successful CI runs were independently checked. Do not attribute those three PRs to the author of that earlier document.

PRs #17–#25 and #27–#28 are confirmed merged into `main`. PR #27 added the Stage 1 host-discovery record (issue #26), linked from README and the roadmap. Issue #26 remains open because the actual local workspace/agent host and first Subject selection still require owner input. The phase controller #6 and readiness issue #16 are open. Issue #16 was deliberately reopened because its owner-only acceptance actions remain pending; closing an issue is not evidence of a human GO decision.

The latest observed validation workflow on the current `main` commit at this audit was successful: [run #69](https://github.com/trainer000001-ctrl/Thebatteries-EmpireOfTheLight/actions/runs/46657668122), commit `58a593f10d2d913a230261e2c018fecd07026e94`, conclusion `success`, 2026-12-01. PR #27 also passed in [run #66](https://github.com/trainer000001-ctrl/Thebatteries-EmpireOfTheLight/actions/runs/46657231203), and PR #28 passed in its PR validation before merge. This confirms the observed repository validation, not runtime readiness.

## 3. Repository governance — current evidence and limitations

### 3.1 What was observed on 2026-12-01

- The repository default branch is `main`, at commit `58a593f10d2d913a230261e2c018fecd07026e94`.
- The branch listing contained 18 refs: `main`, 16 branches whose PRs are confirmed merged, and one unmatched Asmaul Husna provenance branch retained for review.
- GitHub's repository rulesets endpoint returned an empty array.
- GitHub's branch listing reported `protected: false` for every listed branch, including `main`.
- The detailed branch-protection endpoint for `main` returned HTTP 403 (`Resource not accessible by integration`). Therefore, effective protection details could not be read.
- The latest `main` workflow run observed was successful (run #69, linked above).
- There were no open pull requests at the time of this audit.
- The connected GitHub toolset available for this audit exposes branch listing and read operations, but no branch-ref deletion action and no ruleset/branch-protection write action. No branch was deleted and no repository setting was changed during this audit.

**Conclusion:** `main` is not verified as protected. The observed rulesets list is empty and branch metadata reports `protected: false`; do not describe `main` as protected until the owner configures and verifies the effective settings in GitHub.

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

### 3.3 Confirmed merged branch refs — cleanup candidates

The following 16 non-main branch refs each match the exact head SHA of a pull request that GitHub confirms as merged. No later commit exists on these branch refs beyond the corresponding PR head. They are therefore stale PR-head refs and are eligible for deletion after confirming no external automation or local workflow depends on them.

| Branch | Merged PR | Merge commit |
|---|---:|---|
| `blueprint/empire-foundation` | #1 | `bc0a6b03996e017e0e40c63f659bd849cbc2ab70` |
| `subject/system-blueprint-scripture-tools` | #2 | `7d9c38e7e2f8c223241c7f79cb4b4e62dfa576f9` |
| `subject/protection-doctrine-blueprint` | #3 | `27aa75f03457d3ce2faabc406350b182f4ceb21c` |
| `docs/agents-project-portable-separation` | #4 | `805bb82be8dee4f328ff68b96f68132723bcf4da` |
| `maturity/portable-integrity-validation` | #5 | `c089fa7d2ae35c2e535ef8dc245b7c81127dc032` |
| `fix/blueprint-validator-registry-integrity` | #17 | `84a47db38750062ce598f3fa42ba3e19eb169819` |
| `fix/protection-and-gate-evaluation-contracts` | #18 | `f87f68c28c35c938d04f79fe178b2e5b101b5f9a` |
| `feat/explicit-batteries-execution-mode` | #19 | `dda117929c30e140d52ec8e1c15dfa727c14de6d` |
| `feat/agent-run-delegation-workorder-contracts` | #20 | `9c00c957648348c7f325b751b5ce36e7917e6c31` |
| `feat/subject-task-lifecycle-evidence-contracts` | #21 | `25020adcd0dcf19811c63d7e3cb810119908ad5a` |
| `docs/charter-roadmap-alignment` | #22 | `5e52b434ee2367cdafdaf6d2d8e4b3ca2f513a8` |
| `feat/asmaul-husna-provenance` | #23 | `356c659814d09c2f8b8821e514d48910e6942071` |
| `docs/first-vertical-slice-readiness-gate` | #24 | `7838538bfab119aec9f2a053ccad58bb5649df61` |
| `chore/repository-branch-audit` | #25 | `6333f3bc71863d3960211f4113472e527f6629e5` |
| `docs/stage-1-host-discovery` | #27 | `8b0855502a0973c4e1211f4113472e527f6629e5` |
| `docs/readiness-current-snapshot` | #28 | `58a593f10d2d913a230261e2c018fecd07026e94` |

The audit also confirmed that each current branch head SHA exactly matches the corresponding PR's recorded `head_sha`. The PRs were merged via merge commits; GitHub's ahead/behind comparison can report these old PR branches as divergent after squash-style integration. That divergence alone does not mean their merged changes are missing from `main`.

**Cleanup execution status:** deletion has not been performed. The connected GitHub actions available to this audit do not expose branch-ref deletion. The owner can remove the 16 confirmed merged refs from the repository's **Branches** page after reviewing the table above. Keep `main`.

### 3.4 Unmatched branch — preserve pending review

One non-main branch is not the head of any pull request found in the repository's PR history:

| Branch | Current head | Observed content | Decision |
|---|---|---|---|
| `data/asmaul-husna-reference-provenance` | `c616c605e72fa1ff63079c887f8f70f170067367` | An alternative provenance model, a separate reference schema, and source observations for role entries #48 and #65. | **PRESERVE — do not delete or merge automatically.** |

This branch is not identical to merged PR #23. PR #23 established a source-qualified Arabic orthography and transliteration model for all 99 entries. The unmatched branch contains a different research/selection approach for #48 and #65, including source observations not represented in the same form on `main`. A human owner should decide whether any of that research should be intentionally reconciled into the canonical registry. Until then, retain this branch as a review source.

### 3.5 Branch policy from this point forward

- `main` is the only canonical integration branch.
- Create one focused branch per workstream using `feat/<topic>`, `fix/<topic>`, `docs/<topic>`, or `chore/<topic>`.
- Every change targets `main` through a pull request.
- Require the validation workflow to pass before merge.
- After a PR is merged, delete its head branch once no dependent work remains.
- Do not create parallel branches for the same task or retain merged PR branches as working branches.
- Do not merge or delete an unmatched branch until its unique content has been reviewed.

## 4. First Vertical Slice GO / NO-GO checklist

All items below must be checked with evidence before Stage 2:

### Blueprint and repository

- [ ] Issues #7–#15 remain closed or have an explicit owner-approved disposition.
- [ ] No unresolved P0/P1 finding blocks the chosen Subject.
- [ ] Required schemas, regression tests, and repository validator pass on the exact `main` commit selected for Stage 2.
- [ ] The effective `main` ruleset/branch protection is verified Active, including required PR and CI rules, force-push blocking, and deletion restrictions.
- [ ] The 16 merged branch refs listed above have been deleted after confirming no dependency; the unmatched Asmaul Husna provenance branch has an explicit retain/reconcile/discard decision.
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

**Why:** the `main` ruleset is not configured/verified; 16 stale merged-PR refs are identified but not yet deleted; the unmatched Asmaul Husna provenance branch requires an explicit disposition; no first Subject in Focus or human GO decision has been recorded in this repository.

The state may change only through an updated evidence record and an explicit human-owner decision. This document deliberately does not sign a GO on the owner's behalf.

| Field | Owner record |
|---|---|
| First Subject in Focus | Pending |
| Approved scope/version | Pending |
| Ruleset name and Active status | Pending owner verification |
| Required status check | Pending owner verification |
| 16 merged branch refs deleted | Pending owner action |
| Unmatched Asmaul Husna provenance branch disposition | Pending owner review |
| Decision | NO-GO — OWNER ACTION REQUIRED |
| Decision owner | Pending |
| Decision date | Pending |
| Rationale / conditions | Pending |

## 6. Phase boundary

Closing the blueprint phase does not automatically start Stage 2. Until the owner records GO and the required repository controls are verified, the project remains at the entry gate. No application runtime, production protection automation, agent-host integration, or First Vertical Slice is claimed as implemented by this document.
