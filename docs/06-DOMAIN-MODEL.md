# THE SUBJECT — Domain Model

## 1. Core aggregates

### Subject
subject_id, name, subject_type, intent, mission, owner_id, status, desired_outcome, constraints, risk_level. Subject status belongs to the Subject lifecycle state machine, not the worker execution state machine.

### SubjectBrief
subject_brief_id, subject_id, title, subject_type, intent, desired_outcome, owner, scope (include/exclude), constraints, assumptions, acceptance_criteria, risks, risk_level, decision_authority, context_refs, protection metadata, status, created_at, accepted_by/accepted_at, blocked_reason, cancellation_reason, version.

A SubjectBrief is a versioned proposal for one Subject. DRAFT becomes READY when its owner, scope and measurable acceptance criteria are complete. READY becomes ACCEPTED only when the named human decision authority records acceptance. An accepted brief version is immutable; material changes create a new subject_brief_id/version.

### Project / Workspace
Project: project_id, name, mission, owner_id, status.  
Workspace: workspace_id, project_id, root_path, repo_url, branch/remote metadata, host_profile, capability_snapshot. Discover values from the real environment.

### ProtectionCase
case_id, subject_id, title, owner_or_steward, protected_interests, authority_basis, consent_status/consent_basis, scope/exclusions, risk_level, threat_model, evidence_refs (EvidenceRecord IDs), planned_controls, applied_controls, prohibited_side_effects, verification_plan, recovery_plan, approval_requirement, approval_record, verification_result (EvidenceRecord IDs), residual_risks/residual_risk_statement, review_due_at, status, block_reason, closure_reason, closed_at.

DRAFT and INTAKE may contain only the case identity/title/status. Later statuses progressively require authority, consent, threat/evidence, and mitigation data. AUTHORIZED/EXECUTING/VERIFYING require an approval assessment. If HUMAN_APPROVAL_REQUIRED is selected, an APPROVED human decision record is required; NOT_REQUIRED_WITH_BASIS must record the rationale, assessor and timestamp. PROTECTED requires applied controls, PASS verification with evidence, residual-risk statement, and a review date. A schema-valid record does not prove the approver's identity or authority; runtime checks must verify both.

### ProtectedInterest
interest_id, category, description, legitimate_owner_or_steward, purpose, scope, review_date, source_refs, status. Register entries describe what may be protected; they do not independently prove legal authority or ownership.

### MissionPack
pack_id, version, mission_profile, role_ids, required_gates, allowed_tools, delegation_policy, resource_budget, full_swarm_minimum_primary_workers (10 or more; a minimum threshold, not a spawned-worker count), status.

### AgentRole / AgentRun
- AgentRole is a reusable functional template from the 99-role registry.
- AgentRun is created only after the actual host has accepted/queued a spawn and supplied verifiable execution identity.
- `agent_run_id` is THE SUBJECT ledger ID; `spawn_evidence.host_run_id` is the exact host-generated run ID. They are not interchangeable with `role_id` or `work_order_id`.
- AgentRun records host provider, spawn observation timestamp/evidence, parent run, delegation depth, queued/start/end timestamps, observed capabilities/tools, outputs, and terminal reason.
- AgentRun status: QUEUED, ACTIVE, COMPLETED, FAILED, INTERRUPTED, CANCELLED. A role template or planned worker alone cannot create an AgentRun.

### Task / WorkOrder
Task: task_id, subject_id, subject_brief_id, title/goal, execution status, execution_mode, minimum_primary_actual_runs, acceptance_criteria, dependency_ids, owner, risk_level, evidence_record_ids, critic_finding_ids, verification_run_ids, delivery_record_id, timestamps. Task execution status is separate from Subject lifecycle status. Every Task must reference an existing Subject and a SubjectBrief version belonging to that same Subject; the brief must be ACCEPTED before the Task can move from READY to CLAIMED.
WorkOrder: work_order_id, task_id, accountable_owner_id, role_id, team_id, actual_agent_run_id (nullable until a real run is linked), parent_agent_run_id, delegation_depth, pack_id, objective, scope/owned resources, allowed tools, dependency_ids, acceptance_criteria, evidence_required, resource_budget, status.

A WorkOrder is a bounded assignment and may exist before a worker is spawned. `role_id` identifies the reusable job template; `actual_agent_run_id` is a nullable reference to a separate AgentRun ledger record. The old ambiguous `agent_id` and `agent_run_id` WorkOrder fields are not canonical.

### DelegationRequest
delegation_id, task_id, parent_agent_run_id, requested_role_id/team_id, objective, reason, context_refs, scope, dependency_ids, requested_child_depth, allowed_tools, acceptance_criteria, evidence_required, resource_budget, status, requested_at, decision_by, decision_at, decision_reason, resulting_work_order_id, cancellation metadata.

A DelegationRequest is only a request. MYLUFT decides AUTHORIZED, REJECTED, or NARROWED; it does not prove a child AgentRun has been spawned. Scope may only stay equal where justified or become narrower, never broader than parent authority.

### GateEvaluation
evaluation_id, subject_id, task_id, gate_id, owner, reviewer, status, evidence (EvidenceRecord IDs), finding_ids, disposition, disposition_authority, not_applicable_reason, block_reason, evaluated_at. Every evidence entry points to an EvidenceRecord, not arbitrary prose. PASS requires reviewer and non-empty evidence. CONDITIONAL also requires an authorized mitigation/disposition. FAIL requires evidence, findings and disposition. BLOCKED requires a reason. NOT_APPLICABLE requires reviewer and a non-empty rationale. Reviewer independence from owner is an identity/runtime check, not a JSON Schema guarantee. GateEvaluations are immutable result records; corrections create a new evaluation ID.

### CriticFinding
finding_id, task_id, severity, summary, affected_scope, evidence_refs (EvidenceRecord IDs), recommended_fix, owner, status, reviewer, disposition, disposition_reason, reviewed_at, resolved_at.

### VerificationRun
verification_run_id, target_type/target_id, command, environment, exact commit_sha, status, start/completion timestamps, evidence_refs (EvidenceRecord IDs), summary and limitations. A PASS or FAIL must carry observed execution times and non-empty evidence; NOT_RUN/BLOCKED requires a reason.

### DeliveryRecord
delivery_id, task_id, exact commit_sha, remote, branch, push_status, ci_state, timestamps and observed workflow/release references. A commit, push, CI result and deployment are distinct events.

### KnowledgeSource
source_id, source_type (including scripture/research sources and CI runs, test logs, commits, internal artifacts and datasets), title, scripture_id (when applicable), edition_id, language, translator_or_editor, publisher, published_at, locator, url, retrieved_at, rights_status, intended_uses (mandatory/non-empty), license_name/license_url/rights_note, status, checked_at, reviewed_by, review_note, version, created_by/created_at/updated_at, confidence.

KnowledgeSource is the canonical source/edition/rights record. Scripture-specific source types require `scripture_id`, `edition_id`, and `language`; an edition may not be inferred from a provider name. `rights_status` and a non-empty `intended_uses` list are mandatory. UNKNOWN is an explicit state, not permission to retain source text locally, redistribute, or use commercially. Online sources require `retrieved_at`. VERIFIED and DISPUTED records require a reviewer and checked timestamp. UNKNOWN requires a review note. CC_LICENSE requires exact license name, license URL and rights note. Each KnowledgeSource version is immutable once VERIFIED; corrections create a new version. UNKNOWN review status requires an explanatory review note.

### EvidenceRecord
evidence_id, subject_id/task_id (optional), claim, evidence_kind, relation_to_claim, source_id, locator, confidence, limitations, corroborating_evidence_ids, review_status, created_by, created_at, version, reviewed_by/reviewed_at/review_note. An EvidenceRecord references a KnowledgeSource by `source_id` and identifies an exact locator within that source edition. It stores the claim/observation and review, not a duplicate copy of publisher, license, edition or source URL. `VERIFIED` is terminal for that record version; `UNKNOWN` requires an explanatory review note. Avoid storing long copyrighted passages; preserve the locator and a concise claim instead.

### KnowledgeRecord
knowledge_id, category, identifier, title, content_or_summary, provenance_kind, source_record_ids, evidence_record_ids, review_status, version, created_by/created_at, updated_at, reviewed_by/reviewed_at/review_note, origin_note, limitations, interpretation_notes, disagreement_notes. Categories include scripture, textual_witness, hadith, tafsir, prophetic_legacy, angelic_reference, asmaul_husna, user_reflection, scholarly_note, research_summary and technical_reference. Source-based records link source IDs; derived analysis links evidence IDs; user-supplied records state their origin. VERIFIED requires review metadata and evidence references; `UNKNOWN` requires a review note. A verified version is immutable; changes create a new version.

## 2. State machines and transitions

### Knowledge provenance review lifecycle

KnowledgeSource, EvidenceRecord, and KnowledgeRecord each use `NEEDS_REVIEW`, `VERIFIED`, `DISPUTED`, and `UNKNOWN` states, defined in the canonical lifecycle registry.

- `NEEDS_REVIEW` may transition to `VERIFIED`, `DISPUTED`, or `UNKNOWN` after review.
- `DISPUTED` and `UNKNOWN` may return to `NEEDS_REVIEW` only when additional evidence, corrected locators, or a new review version exists.
- `VERIFIED` is terminal for that record version. Do not silently modify a verified source, evidence claim, or knowledge summary; create a new version or record and retain the previous record for traceability.
- `UNKNOWN` requires an explanatory review note. It is not equivalent to PASS or VERIFIED.



The canonical status vocabularies, transitions, terminal states and guards are in `data/lifecycle-registry.json`. JSON Schemas validate that a status is recognized; the eventual runtime must enforce legal transitions, authorization and transition history.

### SubjectBrief lifecycle
DRAFT → READY → ACCEPTED. DRAFT/READY may become BLOCKED or CANCELLED; BLOCKED may return to DRAFT/READY after an owner records the resolution. ACCEPTED and CANCELLED are terminal; create a new brief version for material revisions.

### Subject lifecycle
INTAKE → CONTEXT → DISCOVERY → RESEARCH → DECISION → READY → EXECUTING → INTEGRATING → REVIEW → VERIFIED → APPROVAL (when required) → DELIVERY → LEARNED.

Protection Preflight is a gate/activity for material protection work, not a Subject status; its result is recorded in the applicable Protection Case/GateEvaluation and must be complete before Pack activation or execution.
Discovery may proceed directly to DECISION when research is unnecessary. REVIEW may return to EXECUTING after findings. BLOCKED can resume only after an owner records the blocker resolution and safe resume point. CANCELLED and LEARNED are terminal.

### Task execution lifecycle
READY → CLAIMED → ACTIVE → REVIEW → ACCEPTED.
CLAIMED may return to READY; ACTIVE/REVIEW may become BLOCKED; ACTIVE may fail/cancel. BLOCKED can return to READY/CLAIMED only after owner-approved resolution. ACCEPTED, FAILED and CANCELLED are terminal. ACCEPTED requires acceptance evidence and applicable verification/gate records.

### WorkOrder lifecycle
READY → CLAIMED → ACTIVE → REVIEW → ACCEPTED.
ACTIVE requires a linked AgentRun with observed host spawn evidence. REVIEW requires outputs/evidence. ACCEPTED requires independent acceptance. BLOCKED may resume only with owner approval within the same or narrower scope. ACCEPTED, FAILED and CANCELLED are terminal.

### AgentRun lifecycle
QUEUED → ACTIVE → COMPLETED, FAILED, INTERRUPTED or CANCELLED. Host observations determine transitions and terminal timestamps/reasons. Terminal run records are immutable.

### DelegationRequest lifecycle
REQUESTED → AUTHORIZED, REJECTED, NARROWED or CANCELLED. A NARROWED request may be explicitly authorized after MYLUFT records the accepted narrowed WorkOrder. A request/authorization never proves a host spawn.

### ProtectionCase lifecycle
Progresses from DRAFT/INTAKE through AUTHORITY_REVIEW, THREAT_MODEL, MITIGATION_PLANNED, AUTHORIZED, EXECUTING and VERIFYING. Verification may result in PROTECTED, PARTIALLY_PROTECTED, renewed mitigation or BLOCKED. CLOSED is terminal. The evidence/approval requirements for each status are defined by the Protection Case schema and protection registry.

### GateEvaluation result lifecycle
PASS, CONDITIONAL, FAIL, BLOCKED and NOT_APPLICABLE are immutable evaluation outcomes, not a mutable workflow. A correction creates a new evaluation record and preserves the earlier result.

## 3. Structured evidence contracts

- CriticFinding, VerificationRun and DeliveryRecord each have a dedicated Draft 2020-12 schema. CriticFinding.evidence_refs, VerificationRun.evidence_refs, ProtectionCase.evidence_refs / nested verification evidence, and GateEvaluation.evidence all reference EvidenceRecord IDs.
- Task stores IDs referencing these records; it does not embed arbitrary unvalidated objects.
- VerificationRun ties a command and environment to the exact commit SHA and observed result/evidence.
- DeliveryRecord separately captures exact commit, remote/branch, push result and CI state. Do not infer deployment from CI.

## 4. Invariants

1. One active owner per work order.
2. Dependency DAGs are acyclic.
3. A parent cannot be accepted while required children remain unresolved.
4. AgentRun represents an actual invocation; a Role or Pack does not.
5. Every child spawn is authorized by MYLUFT and within depth/global/per-parent budgets.
6. Accepted implementation records reference final commit SHA and observed CI state.
7. Religious knowledge requires exact provenance and rights review.
8. Inspiration metadata never grants capability or authority.
9. Prophets and angels remain archive-only; Angelic Gate is software assurance.
10. User reminders/preferences are opt-in and user-controlled.
11. A Task execution state never substitutes for its enclosing Subject lifecycle state.
12. Schema-valid transition targets do not prove that a transition was authorized or performed.

## 5. Runtime-only invariants and future enforcement

- One active owner per WorkOrder, dependency DAG acyclicity, parent/child completion, budget aggregation, actual host capacity, identity uniqueness, and transition-history authorization require runtime/transaction enforcement.
- JSON Schema validates one record's shape; it cannot prove that subject_id/subject_brief_id resolve, that the brief is ACCEPTED and belongs to the same Subject, that source_id/source_record_ids/evidence_record_ids resolve, that a host actually spawned a worker, or that a person has legal authority. Runtime/transaction checks must enforce these cross-record invariants.
- The application/runtime is not implemented in this repository; these are contract requirements, not a claim of live enforcement.

## 6. Retention and privacy

Keep credentials out of task payloads and logs. Store only context needed for reproducibility. Scope sensitive project memory, provide retention/deletion controls, and never index private religious practice into general research context without explicit user choice.

## 7. Protection invariants

1. Every Protection Case names a legitimate protected interest and owner/steward.
2. Authority, consent, scope, jurisdiction and prohibited side effects are checked before material action.
3. Child work orders inherit, and cannot expand, parent protection scope or permissions.
4. No Protection Case authorizes targeting people, unauthorized access/surveillance, retaliation, coercion, unlawful censorship or evidence destruction.
5. “PROTECTED” applies only to the declared scope and verification window; it never means zero risk.
6. Residual risk, owner, review date and recovery path are retained.
