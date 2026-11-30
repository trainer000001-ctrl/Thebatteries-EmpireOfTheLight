# Domain Model

## 1. Core aggregates

### Project
`project_id`, name, mission, owner_id, status, created_at, updated_at. Owns workspace registrations and product decisions.

### Workspace
`workspace_id`, project_id, root_path, repo_url, default_branch, working_branch, remote_map, host_profile, capability_snapshot. Values must be discovered from the real environment, never assumed.

### Task
`task_id`, project_id, goal, status, priority, acceptance_criteria, dependency_ids, owner, risk_level, timestamps.

Status vocabulary: `DRAFT`, `READY`, `CLAIMED`, `ACTIVE`, `BLOCKED`, `REVIEW`, `ACCEPTED`, `FAILED`, `CANCELLED`.

### WorkOrder
`work_order_id`, task_id, actual_agent_run_id, role_id, objective, scope, owned_files, owned_globs, allowed_tools, dependency_ids, acceptance_criteria, required_evidence, status.

### AgentRole / AgentRun
- AgentRole is a reusable functional role template.
- AgentRun is one actual host-spawned execution with provider, session ID, start/end, status, capabilities, and outputs.
- Never count a role template as an actual agent run.

### EvidenceRecord
`evidence_id`, claim, source_type, source_url, publisher, published_at, retrieved_at, locator, confidence, limitations, review_status.

### CriticFinding
`finding_id`, task_id, severity, title, evidence, affected_scope, recommended_fix, disposition, reviewer_run_id.

### VerificationRun
`verification_id`, task_id, commit_sha, command, environment, timestamps, status, logs_or_artifacts.

### DeliveryRecord
`delivery_id`, task_id, commit_sha, remote, branch, push_status, ci_status, required_checks, observed_at.

### KnowledgeRecord
`knowledge_id`, category, identifier, content_or_summary, source_records, review_status, version, created_by, updated_at.

Categories: scripture, prophetic_legacy, angelic_reference, asmaul_husna, user_reflection, scholarly_note.

### Scorecard
`scorecard_id`, task_id, rubric_version, dimensions, weights, scores, evidence, overall, blocking_findings, limitations.

## 2. Invariants

1. A task may have many work orders; each work order has one active owner at a time.
2. One actual agent run may execute multiple sequential work orders only when host policy permits and traceability remains intact.
3. Dependency DAGs must be acyclic.
4. A parent task cannot be accepted while required children remain unresolved.
5. Accepted implementation records must reference the final commit SHA and observed CI state.
6. Religious knowledge cannot be published as verified without source provenance and required human review.
7. Inspiration metadata never grants software authority or capability.
8. User remembrance preferences are opt-in and user-controlled.

## 3. Data retention and privacy

- Keep credentials out of task payloads, agent output, and logs.
- Store only context needed for reproducibility.
- Scope sensitive project memory and control access.
- Provide retention/deletion controls.
- Do not index personal religious practice or prayer reminders into general research context without explicit user choice.
