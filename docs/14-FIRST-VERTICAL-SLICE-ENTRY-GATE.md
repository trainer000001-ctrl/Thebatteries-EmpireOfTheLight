# THE SUBJECT — First Vertical Slice Entry Gate

## Status

**Readiness assessment: NO-GO — OWNER ACTION REQUIRED**

This is an evidence-based readiness assessment, not a decision made on behalf of ROCKSOUL. No Stage 2 implementation may begin until the human owner records an explicit GO decision for a defined Subject in Focus.

**Reviewed against main:** `14e99e99d96d8d021ae53f91be6baa45df46ef76`  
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

### Contract hardening merged after W10

These follow-up PRs strengthen the same blueprint contracts; they do not add runtime implementation or authorize Stage 2.

| Follow-up | PR | Scope | Verification evidence |
|---|---:|---|---|
| SubjectBrief identity/lifecycle and full-swarm lower bound | #29 | SubjectBrief own lifecycle; `FULL_BATTERIES_SWARM` accepts 10+ primary runs | PR run #70 and main run #71 passed |
| Task-to-accepted-SubjectBrief traceability | #30 | Required Subject/Brief/risk links and `READY → CLAIMED` guard | PR run #74 and main run #75 passed |
| Knowledge/evidence provenance | #31 | Rights/intended-use requirements; EvidenceRecord and KnowledgeRecord schemas | PR run #77 and main run #78 passed |
| Evidence references and swarm bounds | #32 | EvidenceRecord ID semantics; Mission Pack swarm minimum is a lower bound | PR run #79 and main run #80 passed |
| Scripture source identity | #33 | Scripture-specific sources require scripture ID, edition ID, and language | PR run #81 and main run #82 passed |
| Knowledge provenance review lifecycle | #34 | Versioned source/evidence/knowledge records; canonical review state machines | Merge is present on current `main`; exact-SHA CI status was not returned by the connected status/workflow queries in this refresh |

PR #20, #21 and #22 were already merged into `main` when the earlier gate was prepared; their merged state and successful CI runs were independently checked. Do not attribute those three PRs to the author of that earlier document.

PRs #17–#25 and #27–#28 are confirmed merged into `main`. PRs #29–#34 are also present on `main` and provide the follow-up contract hardening listed above. PR #27 added the Stage 1 host-discovery record (issue #26), linked from README and the roadmap. Issue #26 remains open because the actual local workspace/agent host and first Subject selection still require owner input. The phase controller #6 and readiness issue #16 are open. Issue #16 was deliberately reopened because its owner-only acceptance actions remain pending; closing an issue is not evidence of a human GO decision.

Before the follow-up contract series, main run #69 passed on `58a593f10d2d913a230261e2c018fecd07026e94`. PR/main validation then passed for PRs #29–#33 (runs #70–#82 as itemized above). Current `main` is now `14e99e99d96d8d021ae53f91be6baa45df46ef76` after PR #34. The connected status query and commit-workflow lookup returned no status/workflow records for this exact SHA in this refresh. Therefore, run #82 is the latest verified green main run surfaced here, but it is on predecessor SHA `1360f4dfc0679c05c3a2e39fc9c4d6aeac8ad98f`; do not claim the current SHA is CI-green until exact-SHA validation is observed. This is a documentation/contract readiness statement, not runtime readiness.

## 3. Repository governance — current evidence and limitations

### 3.1 Last directly verified repository-governance snapshot

The settings evidence below was captured against the earlier baseline commit `58a593f10d2d913a230261e2c018fecd07026e94` on 2026-12-01. This refresh did not obtain a newer ruleset/protection read; treat effective `main` protection as **UNVERIFIED** until the owner checks the repository settings directly.

- The repository default branch is `main`, at commit `58a593f10d2d913a230261e2c018fecd07026e94`.
- At the earlier `58a593f...` snapshot, the branch listing contained 18 refs. After PRs #29–#34, the current branch listing contains 25 refs: `main` plus 24 non-main refs. The 16 merged-PR refs in the baseline inventory below are joined by six additional merged PR refs (#29–#34); two unmatched refs remain pending review.
- GitHub's repository rulesets endpoint returned an empty array.
- GitHub's branch listing reported `protected: false` for every listed branch, including `main`.
- The detailed branch-protection endpoint for `main` returned HTTP 403 (`Resource not accessible by integration`). Therefore, effective protection details could not be read.
- The latest `main` workflow run observed was successful (run #69, linked above).
- There were no open pull requests at the time of this audit.
- The connected GitHub toolset available for this audit exposes branch listing and read operations, but no branch-ref deletion action and no ruleset/branch-protection write action. No branch was deleted and no repository setting was changed during this audit.

**Conclusion:** `main` is not verified as protected. The last directly observed rulesets list was empty and branch metadata reported `protected: false`; the detailed protection read returned 403. This refresh could not re-read the effective settings, so do not describe `main` as protected until the owner configures and verifies the effective rules in GitHub.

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

The following 16 non-main branch refs were matched to confirmed merged PRs in the earlier baseline audit. They are the original cleanup set. Six later merged PR refs (#29–#34) are listed separately below. All 22 merged-PR head refs are cleanup candidates only; deletion remains an owner/admin action and must not be performed without checking dependencies.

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

#### Additional merged-PR refs added after the baseline inventory

| Branch | Merged PR | Merge commit |
|---|---:|---|
| `docs-contract/subject-lifecycle-coherence` | #29 | `09d3717063a2b14418383761fc8b154997c98767` |
| `docs-contract/task-subject-traceability` | #30 | `60a3bee9fbdd5503872d7b37e409781e26a4ea18` |
| `docs-contract/knowledge-evidence-provenance` | #31 | `a037b85758a7602a67e5359a73f6304c7a9acd63` |
| `docs-contract/evidence-reference-and-swarm-bounds` | #32 | `6d68fd4889a2755f57cbb2b38afd69dd78d7e81b` |
| `docs-contract/scripture-source-identity` | #33 | `1360f4dfc0679c05c3a2e39fc9c4d6aeac8ad98f` |
| `docs-contract/knowledge-record-review-lifecycle` | #34 | `14e99e99d96d8d021ae53f91be6baa45df46ef76` |

The current branch search returned 25 refs (one `main` and 24 non-main). The 22 merged refs above are identified by their merged PRs; two non-main refs are unmatched and must be reviewed separately before any cleanup.

The baseline audit confirmed that the 16 original branch heads matched their corresponding PR heads. The six later PR branches are recorded above by merge commit. The current inventory is a count of refs, not permission to delete them; verify each branch's current head and dependencies in GitHub before cleanup. GitHub's ahead/behind comparison can report old PR branches as divergent after merge commits; divergence alone does not mean their changes are missing from `main`.

**Cleanup execution status:** deletion has not been performed. The connected GitHub actions available to this audit do not expose branch-ref deletion. The owner can remove the 16 confirmed merged refs from the repository's **Branches** page after reviewing the table above. Keep `main`.

### 3.4 Unmatched branches — preserve pending review

Two non-main refs in the current branch inventory are not mapped to the merged PRs listed above:

| Branch | Current head | Observed content | Decision |
|---|---|---|---|
| `data/asmaul-husna-reference-provenance` | `c616c605e72fa1ff63079c887f8f70f170067367` (last baseline observation) | An alternative provenance model, a separate reference schema, and source observations for role entries #48 and #65. | **PRESERVE — do not delete or merge automatically.** |
| `docs-contract/knowledge-review-lifecycle` | Not retrieved in this refresh | A second review-lifecycle work branch not mapped to merged PR #34; its changes have not been compared file-by-file in this audit. | **PRESERVE pending diff review — do not delete automatically.** |

The Asmaul Husna branch is not identical to merged PR #23. PR #23 established a source-qualified Arabic orthography and transliteration model for all 99 entries. The unmatched branch contains a different research/selection approach for #48 and #65, including source observations not represented in the same form on `main`. A human owner should decide whether any of that research should be intentionally reconciled into the canonical registry.

The second unmatched review-lifecycle branch may overlap with merged PR #34, but overlap is not sufficient proof that every unique change is superseded. Compare its complete diff against `main` before deciding whether to archive, retain, or delete it.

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
- [ ] The 22 merged-PR branch refs listed above have been deleted after confirming no dependency; both unmatched branches have explicit retain/reconcile/discard decisions.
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

**Why:** effective `main` protection remains unverified; 22 merged-PR refs are identified but not deleted; two unmatched branches require explicit review/disposition; the current `main` SHA has no exact-SHA validation evidence surfaced in this refresh; no first Subject in Focus or human GO decision has been recorded in this repository.

The state may change only through an updated evidence record and an explicit human-owner decision. This document deliberately does not sign a GO on the owner's behalf.

| Field | Owner record |
|---|---|
| First Subject in Focus | Pending |
| Approved scope/version | Pending |
| Ruleset name and Active status | Pending owner verification |
| Required status check | Pending owner verification |
| 22 merged-PR branch refs deleted | Pending owner action |
| Two unmatched branch refs dispositioned | Pending owner review |
| Decision | NO-GO — OWNER ACTION REQUIRED |
| Decision owner | Pending |
| Decision date | Pending |
| Rationale / conditions | Pending |

## 6. Phase boundary

Closing the blueprint phase does not automatically start Stage 2. Until the owner records GO and the required repository controls are verified, the project remains at the entry gate. No application runtime, production protection automation, agent-host integration, or First Vertical Slice is claimed as implemented by this document.
