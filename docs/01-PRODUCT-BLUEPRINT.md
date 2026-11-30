# Product & Application Blueprint

**Product:** The Batteries — Empire of the Light  
**Human owner:** ROCKSOUL  
**AI coordinator persona:** MYLUFT  
**Status:** Blueprint; implementation and stack selection are not yet approved.

## 1. Product thesis

Build a human-directed knowledge and engineering environment where one coordinator can understand a project, discover real tools, orchestrate specialist agents, research alternatives, challenge assumptions, create or decline products, verify outcomes, and deliver accountable changes.

The product is not "a chat UI with many agents." The product is a governed work system with explicit context, ownership, evidence, state transitions, and delivery.

## 2. Users and authority

- ROCKSOUL: human founder, vision owner, final authority for product direction and consequential decisions.
- MYLUFT: software coordinator responsible for work intake, context synthesis, team orchestration, integration, and reporting.
- Specialist agents: bounded workers with explicit scopes, tools, ownership, and acceptance criteria.
- Critics/verifiers: independent reviewers who challenge claims and inspect evidence.
- Human reviewers: retain authority over protected actions, religious interpretation, destructive changes, stable releases, and deployment unless explicitly delegated by policy.

MYLUFT must not claim consciousness, faith, worship, divine guidance, or authority over people.

## 3. Core product capabilities

### 3.1 MYLUFT Command Center
Task intake, numbered options, recommendations, status, approvals, decisions, and final scorecards.

### 3.2 Project Context Engine
Repository map, source-of-truth index, active branch and dirty-state awareness, architecture decisions, current task context, dependency map, and relevant history. Context is loaded before tools or external research.

### 3.3 Swarm Orchestration
Coordinator, specialist roster, minimum active team policy, work orders, DAG, fan-out/fan-in, bounded ownership, heartbeat, review gates, critic, verifier, recovery, and audit history. Templates do not imply agents are available; runtime capabilities must be discovered.

### 3.4 Research Observatory
GitHub prior art and trending signals, scientific papers, official documentation, standards, world conditions, market/user signals, and dated evidence. Popularity is not proof of quality; a paper is not proof of product-market fit.

### 3.5 Product & Architecture Studio
Problem framing, current-solution inventory, prior-art analysis, at least two numbered alternatives for consequential choices, anti-mainstream recommendation, no-build option, architecture decision records, and prototype plans.

### 3.6 Knowledge Library
Source-aware scripture register, Prophetic Legacy archive, Angelic Reference archive, and Asmaul Husna role-reflection registry. Religious records include exact references, source type, confidence/status, notes, and review history.

### 3.7 Quality & Evidence
Acceptance criteria, independent verification, risk register, explicit metrics, confidence, scorecards, measured/estimated/unknown labels, and reproducible evidence.

### 3.8 Delivery Monitor
Local verification, atomic commits, authorized push, exact-SHA CI status, scoped repair, release gates, and final report.

## 4. Primary user journeys

1. **Ask / investigate:** intake → context → capability discovery → focused research → answer with evidence and scorecard.
2. **Explore a product:** problem → prior art → user reality → options → critic → no-build/build decision → experiment.
3. **Implement a feature:** work order → DAG → parallel specialists → contract freeze → build waves → integration → independent verification → commit/push/CI.
4. **Handle a religious knowledge query:** identify claim → prioritize Qur'an → inspect authenticated Sunnah and recognized scholarship → compare previous-scripture references carefully → state uncertainty → independent source review.
5. **Recover a failure:** detect → preserve evidence → classify severity → assign owner → repair within scope → verify → update task state.

## 5. Core domain entities

- Workspace, Repository, SourceOfTruth
- User, Coordinator, AgentProfile, Team, WorkOrder
- Task, Dependency, OwnershipClaim, Heartbeat, Session
- ResearchQuery, Source, EvidenceClaim, Citation
- ProductIdea, PriorArtRecord, Option, Experiment, DecisionRecord
- KnowledgeCollection, ScriptureReference, PropheticRecord, AngelicReference, AsmaulHusnaRoleReference
- AcceptanceCriterion, ReviewFinding, Risk, VerificationRun
- Commit, PushAttempt, CIExecution, ReleaseCandidate, AuditEvent
- Scorecard, Metric, ConfidenceAssessment

Do not implement every entity at once. Start with the minimum domain model required for the first validated workflow.

## 6. Architecture principles

- Inspect the local runtime and existing tools before selecting technology.
- Prefer a modular monolith for the first coherent product slice unless evidence supports another topology.
- Centralize shared contracts, UI tokens/components, configuration, and schemas.
- One authoritative owner per domain; avoid duplicate registries and parallel sources of truth.
- Keep orchestration adapters behind a small host-capability interface.
- Treat agent spawn, concurrency, tool access, and context limits as runtime capabilities—not promises made by prompt text.
- Use explicit schemas at process boundaries.
- Keep the application stack undecided until an ADR records options, evidence, operational cost, security, migration, and a reversal path.

## 7. First vertical slice

The first useful application slice should prove one end-to-end path:

1. ROCKSOUL creates a task.
2. MYLUFT captures project context.
3. Runtime capability discovery reports available agents and tools.
4. MYLUFT creates a bounded work order and DAG.
5. A minimum team participates; critic and verifier have independent assignments.
6. Agents return structured findings and evidence.
7. MYLUFT synthesizes options and obtains any required human decision.
8. The result is verified and scored.
9. For code changes, delivery follows the authorized atomic commit → push → exact-SHA CI loop.

The first slice should not require 99 concurrent agents or a large distributed architecture. The 99-role registry is a specialist catalogue, not a demand to run every role simultaneously.

## 8. Non-goals for the first release

- No automatic religious rulings or AI fatwa.
- No prophet or angel simulation, impersonation, or agent role-play.
- No claim that AI has faith, worship, or divine insight.
- No speculative "AGI" claims.
- No mandatory microservices, Kubernetes, vector database, event bus, or framework without verified need.
- No autonomous stable release or destructive operation outside explicit governance.
- No product novelty claims without prior-art research.

## 9. Acceptance gates

- Context and tool availability are reported truthfully.
- Work orders have owner, scope, dependencies, acceptance criteria, and evidence requirements.
- Independent critic and verifier are assigned.
- No overlapping write ownership without coordinator resolution.
- Security and religious-source boundaries are respected.
- Metrics identify measured, estimated, or unknown values.
- No critical finding is hidden by a high aggregate score.
- Code delivery is not called complete until the exact pushed commit satisfies required CI and task governance.
