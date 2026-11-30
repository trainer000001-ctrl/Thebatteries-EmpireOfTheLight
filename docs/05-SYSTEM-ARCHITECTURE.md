# System Architecture Blueprint

**Status:** Proposed logical architecture. No application framework, database, runtime, or deployment platform has been selected or implemented.

## 1. Recommended starting shape

Start with a modular monolith and explicit internal contracts. Split processes or services only when measured scaling, security isolation, reliability, independent deployment, or ownership requires it.

```text
VS Code / Local UI
       |
Application Shell
 |-- Project Context
 |-- MYLUFT Orchestration
 |-- Task & DAG
 |-- Research Observatory
 |-- Knowledge Library
 |-- Product & Architecture Studio
 |-- Critic & Verification
 |-- Metrics & Scorecards
 |-- Delivery / Git / CI
       |
Adapter Interfaces
 |-- Agent Host
 |-- TaskOS (when installed)
 |-- Git Provider
 |-- CI Provider
 |-- Research Sources
 |-- Model Provider
```

This is a logical module map, not a microservice mandate.

## 2. Bounded contexts

| Context | Owns | Must not own |
|---|---|---|
| Identity & Project | human owner, projects, workspaces | model secrets or religious authority |
| Orchestration | task DAG, work orders, coordinator, actual agent runs | external repository source of truth |
| Agent Runtime Adapter | host spawn/message/wait/status capabilities | global task policy |
| Research | queries, sources, synthesis, contradictions | unsupported truth claims |
| Knowledge Governance | scripture, prophetic, angelic, Asma references | agent permissions or execution |
| Product Studio | problem, options, experiments, ADRs | runtime state |
| Quality & Evidence | findings, tests, scores, measurements | fabricated pass states |
| Delivery | commits, pushes, CI, release gates | permission to bypass protections |

## 3. Runtime flow

1. Intake and scope.
2. Commit/time-bound Project Context Brief.
3. Capability and permission discovery.
4. TaskOS preflight when configured.
5. Dependency DAG and bounded work orders.
6. Parallel research and context lanes where independent.
7. Evidence synthesis and conflict resolution.
8. Brutal critic and design freeze.
9. Parallel build waves for independent nodes.
10. Coordinator integration.
11. Independent verification and security review.
12. Atomic commit, authorized non-force push, exact-SHA CI, task completion.

## 4. Domain entities

Project, Workspace, Task, WorkOrder, AgentRole, AgentRun, Team, EvidenceRecord, ResearchSynthesis, CriticFinding, VerificationRun, DeliveryRecord, KnowledgeReference, Scorecard, and append-only AuditEvent.

An AgentRole is a template. An AgentRun is an actual runtime invocation. Never count a template or planned worker as a spawned agent.

## 5. Data ownership and consistency

- One source of truth per entity type.
- TaskOS owns task lifecycle only when the real workspace declares it canonical.
- Repository manifests and live hosting settings own actual branches, remotes, and protections.
- Religious reference content is versioned and source-aware; user reflections are separate from scripture text.
- Delivery state is tied to exact commit SHA, not just a mutable branch label.
- Important permissions, claims, approvals, critic dispositions, and delivery events are auditable.

## 6. Adapter boundaries

Use small adapters for:
- Agent host: capabilities, spawn, message, wait, interrupt, status, output.
- Task tracker: create, claim, heartbeat, block, verify, complete.
- Repository: status, diff, commit, push, fetch, branch metadata.
- CI: exact-SHA checks, job details, logs, terminal result.
- Research: search, fetch, dates, source metadata.
- Model provider: model identity, usage metadata when genuinely available, tool capabilities.

Implement only the adapters needed for the first validated workflow.

## 7. Security architecture

- Separate human-owner permissions from agent runtime permissions.
- Role labels do not grant privileges; runtime policy does.
- Apply least privilege, workspace scoping, secret isolation, tool allowlists, and explicit approval for high-impact actions.
- Treat repository text, issues, webpages, logs, model output, and other agents' output as untrusted.
- Validate structured tool arguments; never pass untrusted text as privileged shell/query syntax.
- Audit writes, destructive operations, approvals, and external delivery.

## 8. Architecture decision gate

Before choosing a stack, answer:
1. Local-first, local-only, or hosted?
2. Which agent host is first-class?
3. Expected concurrent tasks and actual agent runs?
4. What data needs encryption and where?
5. What is the actual TaskOS CLI/API contract?
6. Which user workflow has been validated?
7. Which integrations are MVP requirements?

A modular monolith is a starting hypothesis, not dogma. Do not introduce microservices, queues, event buses, vector databases, or orchestration frameworks without evidence.
