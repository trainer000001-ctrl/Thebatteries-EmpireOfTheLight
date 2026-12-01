# THE SUBJECT — Contract Catalog & Change Policy

**Status:** Canonical navigation and change policy for blueprint contracts. Individual schemas and registries remain authoritative for their own machine-readable definitions.

## 1. Purpose and authority

This catalog explains where each contract lives, how aggregates relate, and how contract changes are delivered safely. It does not replace the schemas, registries, or runtime authorization checks.

Use this authority order:

1. **JSON Schemas** define the shape, required fields, primitive constraints, and per-record status vocabulary.
2. **Canonical data registries** define controlled catalogues and policy: roles, Mission Packs, lifecycle states/transitions, Angelic Gate checkpoints, protected interests, and scripture/source tools.
3. **Validator and regression tests** enforce the repository-wide invariants that can be checked before a runtime exists.
4. **Domain model and assurance documents** explain aggregate meaning, lifecycle guards, trust boundaries, and runtime-only obligations.
5. **README and other overview material** provide navigation and summaries; they do not override a contract.

If an overview and a schema disagree, do not choose the more convenient statement. Identify the intended aggregate, correct its schema/registry, then update dependent documents, validator expectations, fixtures, and tests in the same focused change.

## 2. Aggregate and contract map

| Aggregate / concept | Canonical contract | Meaning |
|---|---|---|
| Subject | `schemas/subject.schema.json` | The durable work target and its lifecycle |
| SubjectBrief | `schemas/subject-brief.schema.json` | A versioned proposal defining intent, scope, authority, and acceptance criteria |
| Task | `schemas/task.schema.json` | An executable unit of work tied to a Subject and accepted SubjectBrief, with optional EvidenceRecord links |
| WorkOrder | `schemas/agent-work-order.schema.json` | A bounded assignment with one accountable owner, scope, tools, and evidence |
| AgentRun | `schemas/agent-run.schema.json` | A ledger record for an execution that the actual host has observed |
| DelegationRequest | `schemas/delegation-request.schema.json` | A request for MYLUFT to authorize, reject, or narrow a child WorkOrder |
| ProtectionCase | `schemas/protection-case.schema.json` | Authority, protected interests, safeguards, evidence, verification, and residual risk |
| GateEvaluation | `schemas/gate-evaluation.schema.json` | One immutable result for one assurance checkpoint |
| KnowledgeSource | `schemas/knowledge-source.schema.json` | Versioned source/edition/rights record; review lifecycle uses status |
| EvidenceRecord | `schemas/evidence-record.schema.json` | Versioned claim/observation; review lifecycle uses review_status |
| KnowledgeRecord | `schemas/knowledge-record.schema.json` | Versioned knowledge summary; review lifecycle uses review_status |
| CriticFinding | `schemas/critic-finding.schema.json` | An evidence-backed finding and its disposition |
| VerificationRun | `schemas/verification-run.schema.json` | An observed verification command/result tied to an exact commit SHA |
| DeliveryRecord | `schemas/delivery-record.schema.json` | Separate evidence for commit, push, CI, and release state |
| KnowledgeSource | `schemas/knowledge-source.schema.json` | Canonical source type (including CI runs, test logs, commits and datasets), scripture/edition/language identity where applicable, locator, mandatory rights status/intended uses, retrieval, license identity and review metadata |
| EvidenceRecord | `schemas/evidence-record.schema.json` | A claim or observation linked to one KnowledgeSource and exact locator |
| KnowledgeRecord | `schemas/knowledge-record.schema.json` | A versioned summary with explicit source-based, user-supplied, or derived provenance |
| MissionPack | `schemas/mission-pack.schema.json` and `data/mission-pack-registry.json` | A reusable role-template and policy configuration; full-swarm worker threshold is a minimum, not evidence of running agents |
| AgentRole | `data/asmaul-husna-role-registry.json` | A reusable functional role template, not an AgentRun |

Additional canonical registries:

- `data/lifecycle-registry.json` — status vocabularies, permitted transitions, terminal states, and transition guards.
- `data/angelic-gate-registry.json` — the ten software assurance checkpoints.
- `data/protection-principles.json` — protected-interest categories and Protection Case policy.
- `data/scripture-register.json` and `data/scripture-tools-registry.json` — four-scripture source and provider guidance.
- `data/prophetic-legacy.json` and `data/angelic-reference.json` — educational archives, not worker or agent catalogues.
- `schemas/asmaul-husna-role-registry.schema.json` — validation contract for the 99-role registry and source-qualified reference metadata.

## 3. Aggregate relationships

The normal work graph is:

```text
Subject
  ├── SubjectBrief (versioned proposal; owner-accepted before execution)
  └── Task (references the same Subject and an accepted SubjectBrief)
       ├── EvidenceRecord IDs (optional evidence links)
       ├── WorkOrder
       │    └── AgentRun (only after real host spawn evidence)
       ├── DelegationRequest
       │    └── resulting WorkOrder (authorization is not a spawn)
       ├── CriticFinding
       ├── VerificationRun
       ├── GateEvaluation
       └── DeliveryRecord

KnowledgeSource → EvidenceRecord → KnowledgeRecord
```

Key distinctions:

- A Subject is not a Task. Subject lifecycle describes the mission; Task lifecycle describes execution.
- A SubjectBrief is not an approval by itself. A brief becomes `ACCEPTED` only with a recorded human decision authority, acceptance actor, and timestamp.
- Every Task must reference an existing `subject_id` and a `subject_brief_id` belonging to that same Subject. Optional `evidence_record_ids` link Task decisions and findings to the canonical evidence trail. The referenced SubjectBrief must be `ACCEPTED` before the Task may move from `READY` to `CLAIMED`. This cross-record invariant is enforced by runtime/transaction logic; Draft 2020-12 validation of one Task record cannot prove the referenced records exist, match, or have the required status.
- A WorkOrder may be `READY` before an agent exists. It may become `ACTIVE` only when linked to an AgentRun with host evidence.
- An AgentRole, MissionPack member, planned worker, or delegated request is not an AgentRun.
- A DelegationRequest's `AUTHORIZED` state records MYLUFT's decision; it does not prove the host spawned the child.
- KnowledgeSource is the source metadata anchor; EvidenceRecord points to its source ID and locator; KnowledgeRecord aggregates evidence/source links without duplicating edition and rights metadata.
- `intended_uses` is mandatory and non-empty. Rights status `UNKNOWN`, `RESTRICTED`, or `PERMISSION_REQUIRED` permits only metadata cataloguing, citation, and private research without retaining source text; it does not permit summaries, quotations, local source-text storage, redistribution, or commercial use. CC_LICENSE records require the exact license name, license URL and rights note.
- GateEvaluations are immutable result records. A correction creates a new evaluation rather than rewriting the prior result.
- Commit, push, CI, release, and deployment are distinct events. A green CI result is not proof of deployment.

## 4. Lifecycle ownership

The canonical state vocabulary and allowed transition graph live only in `data/lifecycle-registry.json`. Each lifecycle entry must point to a schema whose status enum matches exactly; `scripts/validate_blueprint.py` checks this agreement.

| Aggregate | Lifecycle responsibility |
|---|---|
| Subject | INTAKE through LEARNED, with BLOCKED/CANCELLED |
| SubjectBrief | DRAFT, READY, BLOCKED, ACCEPTED, CANCELLED |
| Task | READY, CLAIMED, ACTIVE, BLOCKED, REVIEW, ACCEPTED, FAILED, CANCELLED; READY→CLAIMED requires an accepted matching SubjectBrief |
| WorkOrder | READY, CLAIMED, ACTIVE, BLOCKED, REVIEW, ACCEPTED, FAILED, CANCELLED |
| AgentRun | QUEUED, ACTIVE, COMPLETED, FAILED, INTERRUPTED, CANCELLED |
| DelegationRequest | REQUESTED, AUTHORIZED, REJECTED, NARROWED, CANCELLED |
| ProtectionCase | DRAFT, INTAKE, AUTHORITY_REVIEW, THREAT_MODEL, MITIGATION_PLANNED, AUTHORIZED, EXECUTING, VERIFYING, PROTECTED, PARTIALLY_PROTECTED, BLOCKED, CLOSED |
| GateEvaluation | PASS, CONDITIONAL, FAIL, BLOCKED, NOT_APPLICABLE |
| KnowledgeSource | NEEDS_REVIEW, VERIFIED, DISPUTED, UNKNOWN; VERIFIED is terminal per version |
| EvidenceRecord | NEEDS_REVIEW, VERIFIED, DISPUTED, UNKNOWN; VERIFIED is terminal per version |
| KnowledgeRecord | NEEDS_REVIEW, VERIFIED, DISPUTED, UNKNOWN; VERIFIED is terminal per version |

**Protection Preflight is a gate/activity, not a Subject lifecycle status.** For material protection work it must complete before Mission Pack activation or the relevant execution transition. Its outcome and evidence belong in the Protection Case and applicable GateEvaluations.

Knowledge provenance review follows NEEDS_REVIEW → VERIFIED/DISPUTED/UNKNOWN. DISPUTED and UNKNOWN may return to NEEDS_REVIEW when a new review version is created; VERIFIED is immutable and terminal for that version. UNKNOWN requires a review note.\n\nA JSON Schema validates an individual record's shape and recognized status. The runtime must still enforce allowed transitions, authorization, identity, transition history, aggregate invariants, and cross-record reference resolution (including Task-to-Subject/SubjectBrief matching and EvidenceRecord/KnowledgeRecord source/evidence IDs).

## 5. Execution-mode contract

Every Task explicitly selects one mode:

- `STANDARD` is the default. `minimum_primary_actual_runs` is bounded from 0 through 9; no ten-run minimum applies.
- `FULL_BATTERIES_SWARM` must be explicitly selected. `minimum_primary_actual_runs` is a lower bound of **at least 10**; a larger value is valid when the host and owner-approved budget support it.

The field is a planned acceptance threshold, not proof that any worker was spawned. Actual worker count and identity come from linked AgentRun records and observed host evidence. The MYLUFT coordinator is outside the primary-worker count. Mission Pack roster size is not a worker count. `full_swarm_minimum_primary_workers` is a lower-bound policy value (10 or more); the canonical registry currently configures 10 as the baseline minimum. A larger configured threshold is valid.

If a required full swarm is unavailable, record `SWARM_UNAVAILABLE`. Degraded execution requires explicit owner authorization and an honest record of missing capacity/reviews.

## 6. Protection and assurance semantics

- A ProtectionCase begins as an intake record, not a claim that an asset is protected.
- `AUTHORIZED`, `EXECUTING`, and `VERIFYING` require the approval assessment defined by the Protection Case schema.
- `PROTECTED` requires applied controls, PASS verification evidence, a residual-risk statement, and a review date; it never means zero risk.
- `PARTIALLY_PROTECTED` requires explicit remaining gaps and residual risk.
- CriticFinding.evidence_refs, VerificationRun.evidence_refs, ProtectionCase.evidence_refs (including nested threat and verification records), and GateEvaluation.evidence contain EvidenceRecord IDs, not free-form explanations. Each EvidenceRecord points to a KnowledgeSource ID and exact locator. Cross-record resolution is a runtime/store invariant.
- Gate `PASS` requires a reviewer and non-empty EvidenceRecord IDs. `CONDITIONAL` requires an authorized disposition. `FAIL` requires findings and disposition. `BLOCKED` and `NOT_APPLICABLE` require their reasons.
- JSON Schema cannot establish that a person truly holds the claimed authority or that a reviewer is independent. Runtime/signed-review controls must establish those facts.

## 7. Schema and registry versioning

Every schema has a stable `$id` with a semantic version. Apply this policy:

- **Major:** incompatible changes, including new required fields, removed fields, changed field meaning, or removed/renamed status values.
- **Minor:** backward-compatible optional fields or additive enum/registry values that do not invalidate existing records.
- **Patch:** clarifications or fixes that do not change accepted/rejected instance behavior.

Registry versions follow the same compatibility principle. If a registry changes a state machine, update its schema enum, transition map, guards, documentation, validator and tests together.

Do not silently reinterpret or renumber the 99 role references, change the established numbering anchors, or treat Asmaul Husna metadata as software identity or permission.

## 8. Required change workflow

For every substantive contract change:

1. Identify the aggregate and its canonical schema/registry.
2. Trace consumers, cross-references, status transitions, and documentation.
3. Update the schema and/or registry with the correct version change.
4. Update the domain model, orchestration, portable constitution, README/catalogue, and other affected documents.
5. Update validator checks and both positive and negative fixtures.
6. Run the full regression suite and repository validator.
7. Inspect the final diff for accidental scope changes and contradictory vocabulary.
8. Deliver through a focused PR and verify CI on the exact PR head SHA.

Repository commands:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -v
python3 scripts/validate_blueprint.py
```

## 9. Validation boundary

Current validation checks schema syntax/validity, selected cross-registry invariants, state-vocabulary alignment, portable constitution parity, local documentation links, and regression fixtures.

It does **not** prove:
- live AgentRun spawning or real concurrent execution;
- that a referenced ID exists in a future database;
- authorization, human identity, consent, or reviewer independence;
- runtime transition enforcement or transactional consistency;
- provider connectivity, scripture interpretation, or rights beyond the recorded source metadata;
- production security, threat detection, deployment, or zero risk.

Those requirements remain explicit implementation and evidence obligations. The repository is blueprint-first until the relevant runtime capability exists and is observed.
