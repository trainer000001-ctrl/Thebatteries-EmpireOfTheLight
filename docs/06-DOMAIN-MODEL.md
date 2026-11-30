# THE SUBJECT — Domain Model

## 1. Core aggregates

### Subject
subject_id, name, subject_type, intent, mission, owner_id, status, desired_outcome, constraints, risk_level.

### SubjectBrief
brief_id, subject_id, context_refs, scope, exclusions, assumptions, acceptance_criteria, decision_authority, risks, created_at, version.

### Project / Workspace
Project: project_id, name, mission, owner_id, status.  
Workspace: workspace_id, project_id, root_path, repo_url, branch/remote metadata, host_profile, capability_snapshot. Discover values from the real environment.

### ProtectionCase
case_id, subject_id, title, owner_or_steward, protected_interests, authority_basis, consent_status/consent_basis, scope/exclusions, risk_level, threat_model, evidence_refs, planned_controls, applied_controls, prohibited_side_effects, verification_plan, recovery_plan, approval_requirement, approval_record, verification_result, residual_risks/residual_risk_statement, review_due_at, status, block_reason, closure_reason, closed_at.

DRAFT and INTAKE may contain only the case identity/title/status. Later statuses progressively require authority, consent, threat/evidence, and mitigation data. AUTHORIZED/EXECUTING/VERIFYING require an approval assessment. If HUMAN_APPROVAL_REQUIRED is selected, an APPROVED human decision record is required; NOT_REQUIRED_WITH_BASIS must record the rationale, assessor and timestamp. PROTECTED requires applied controls, PASS verification with evidence, residual-risk statement, and a review date. A schema-valid record does not prove the approver's identity or authority; runtime checks must verify both.

### ProtectedInterest
interest_id, category, description, legitimate_owner_or_steward, purpose, scope, review_date, source_refs, status. Register entries describe what may be protected; they do not independently prove legal authority or ownership.

### MissionPack
pack_id, version, mission_profile, role_ids, required_gates, allowed_tools, delegation_policy, resource_budget, status.

### AgentRole / AgentRun
- AgentRole is a reusable functional template from the 99-role registry.
- AgentRun is created only after the actual host has accepted/queued a spawn and supplied verifiable execution identity.
- `agent_run_id` is THE SUBJECT ledger ID; `spawn_evidence.host_run_id` is the exact host-generated run ID. They are not interchangeable with `role_id` or `work_order_id`.
- AgentRun records host provider, spawn observation timestamp/evidence, parent run, delegation depth, queued/start/end timestamps, observed capabilities/tools, outputs, and terminal reason.
- The AgentRun status is QUEUED, ACTIVE, COMPLETED, FAILED, INTERRUPTED, or CANCELLED. A role template or planned worker alone cannot create an AgentRun.

### Task / WorkOrder
Task: task_id, subject_id, goal, status, priority, execution_mode, minimum_primary_actual_runs, acceptance_criteria, dependency_ids, owner, risk_level, timestamps.  
WorkOrder: work_order_id, task_id, accountable_owner_id, role_id, team_id, actual_agent_run_id (nullable until a real run is linked), parent_agent_run_id, delegation_depth, pack_id, objective, scope/owned resources, allowed tools, dependency_ids, acceptance_criteria, evidence_required, resource_budget, status.

A WorkOrder is a bounded assignment and may exist before a worker is spawned. `role_id` identifies the reusable job template; `actual_agent_run_id` is a nullable reference to a separate AgentRun ledger record. The old ambiguous `agent_id` and `agent_run_id` WorkOrder fields are not canonical.

### DelegationRequest
delegation_id, task_id, parent_agent_run_id, requested_role_id/team_id, objective, reason, context_refs, scope, dependency_ids, requested_child_depth, allowed_tools, acceptance_criteria, evidence_required, resource_budget, status, requested_at, decision_by, decision_at, decision_reason, resulting_work_order_id, cancellation metadata.

A DelegationRequest is only a request. MYLUFT decides AUTHORIZED, REJECTED, or NARROWED; it does not prove a child AgentRun has been spawned. Scope may only stay equal where justified or become narrower, never broader than parent authority.

### GateEvaluation
gate_evaluation_id, subject_id, task_id, gate_id, owner, reviewer, status, evidence_refs, findings, disposition, disposition_authority, not_applicable_reason, block_reason, evaluated_at. PASS requires reviewer and non-empty evidence. CONDITIONAL also requires an authorized mitigation/disposition. FAIL requires evidence, findings and disposition. BLOCKED requires a reason. NOT_APPLICABLE requires reviewer and a non-empty rationale. Reviewer independence from owner is an identity/runtime check, not a JSON Schema guarantee.

### EvidenceRecord
evidence_id, claim, source_type, source_url, publisher, published_at, retrieved_at, edition, locator, license, confidence, limitations, review_status.

### KnowledgeRecord
knowledge_id, category, identifier, content_or_summary, source_records, review_status, version, created_by, updated_at. Categories include scripture, textual_witness, hadith, tafsir, prophetic_legacy, angelic_reference, asmaul_husna, user_reflection, scholarly_note.

### CriticFinding / VerificationRun / DeliveryRecord
Findings include severity, evidence, affected scope, recommended fix, disposition and reviewer. Verification records command/environment/commit SHA/status/logs. Delivery records exact SHA, remote, branch, push status and CI state.

## 2. State vocabularies

Subject lifecycle: INTAKE, CONTEXT, DISCOVERY, RESEARCH, DECISION, READY, EXECUTING, INTEGRATING, REVIEW, VERIFIED, APPROVAL, DELIVERY, LEARNED, BLOCKED, CANCELLED.

Agent/task execution: READY, CLAIMED, ACTIVE, BLOCKED, REVIEW, ACCEPTED, FAILED, CANCELLED.

Gate evaluation: PASS, CONDITIONAL, FAIL, BLOCKED, NOT_APPLICABLE.

## 3. Invariants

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

## 4. Retention and privacy

Keep credentials out of task payloads and logs. Store only context needed for reproducibility. Scope sensitive project memory, provide retention/deletion controls, and never index private religious practice into general research context without explicit user choice.

## 5. Protection invariants

1. Every Protection Case names a legitimate protected interest and owner/steward.
2. Authority, consent, scope, jurisdiction and prohibited side effects are checked before material action.
3. Child work orders inherit, and cannot expand, parent protection scope or permissions.
4. No Protection Case authorizes targeting people, unauthorized access/surveillance, retaliation, coercion, unlawful censorship or evidence destruction.
5. “PROTECTED” applies only to the declared scope and verification window; it never means zero risk.
6. Residual risk, owner, review date and recovery path are retained.
