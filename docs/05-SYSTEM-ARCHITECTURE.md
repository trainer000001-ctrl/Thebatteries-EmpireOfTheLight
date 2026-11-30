# THE SUBJECT — System Architecture Blueprint

**Status:** Proposed logical architecture. No application framework, database, agent runtime, or deployment platform is selected or implemented.

## 1. Starting shape

Start with a modular monolith and explicit internal contracts. Split processes/services only when measured scale, security isolation, reliability, independent deployment, or ownership requires it.

## 2. Logical architecture

```text
ROCKSOUL — Human Interface / Approval
        |
SUBJECT CORE — Intake / Subject Brief / Lifecycle
        |
MYLUFT COMMAND CORE — Pack Selection / DAG / Delegation
        |
        +-- EMPIRE GOVERNANCE — Policy / Risk / Approval
        +-- MOONWITNESS OBSERVATORY — Research / Sources / Evidence
        +-- THE BATTERIES — Teams / Roles / Packs / Agent Runs
        +-- KNOWLEDGE GATEWAY — Four Scriptures / Archives
        +-- QUALITY CORE — Critic / Security / Verification / Gates
        |
DELIVERY & LEARNING — Git / CI / Release / Audit / Memory
        |
ADAPTERS — Agent Host / Task Tracker / Repository / CI / Providers
```

This is a logical module map, not a microservice mandate.

## 3. Bounded contexts

| Context | Owns | Must not own |
|---|---|---|
| Subject Core | Subject, brief, lifecycle, outcome | Agent-provider secrets |
| Human Governance | owner, approvals, permissions, audit | Agent runtime state |\n| Protection & Resilience | protected interests, Protection Cases, threat models, controls, recovery and verification | Unlimited action authority or automated claims of zero risk |
| MYLUFT Orchestration | Pack selection, DAG, work orders, delegation | Unverified runtime capabilities |
| Batteries Registry | teams, role templates, packs, Agent Run ledger | Divine or religious authority |
| Agent Runtime Adapter | host capability, spawn/message/wait/status | Global mission policy |
| Moonwitness Observatory | research, source metadata, evidence | Unsupported truth claims |
| Scripture Gateway | four-book references, editions, tools and rights | Agent permissions or religious rulings |
| Prophetic/Angelic Archives | 25/10 source-aware archive records | Agent roster or simulation |
| Empire Governance | mission principles, risk and approval rules | Runtime credentials |
| Angelic Gate | assurance checkpoint results | Angelic archive records |
| Product Studio | options, experiments and ADRs | Runtime status |
| Quality Core | findings, verification, scorecards | Fabricated pass state |
| Delivery | commit, push, CI and release records | Authority to bypass protections |
| Learning & Audit | decisions, provenance, retention and continuity | Excess personal data |

## 4. Runtime flow

Subject intake → context brief → capability and permission discovery → Protection Preflight (when material) → governance preflight → Pack selection → task DAG/work orders → parallel independent waves → delegated child tasks if approved → integration → critic/security/verifier → Angelic Gate evaluations → human approval where required → authorized delivery → source/decision archive.

## 5. Adapter boundaries

Use narrow adapters for:
- Agent host: capability discovery, spawn, message, wait, interrupt, status, output.
- Task tracker: create, claim, heartbeat, block, verify and complete.
- Repository: status, diff, commit, push, fetch, branch metadata.
- CI: exact-SHA check state, job details, logs and terminal result.
- Research: search, fetch, dates, publisher and citation metadata.
- Scripture providers: corpus, edition, locator, translation, rights and retrieval metadata.
- Model provider: model identity and usage metadata only when genuinely exposed.

Implement only adapters needed for the first validated workflow. TaskOS or any other tool is optional and must be discovered, not assumed.

## 6. Data and consistency

- One source of truth per entity.
- Role template ≠ Agent Run.
- Mission Pack ≠ live swarm.
- Archive callsign ≠ canonical religious name or agent identity.
- Angelic Gate ≠ angel archive.
- Textual witness ≠ claim of original revelation.
- Delivery record is tied to exact commit SHA, not a mutable branch label.
- Every source, approval, delegation, gate result and delivery event is auditable.

## 7. Security architecture

Separate human-owner authority from agent runtime permissions. Role labels do not grant privileges. Use least privilege, workspace scoping, secret isolation, tool allowlists and explicit approval for high-impact actions. Treat repository text, web pages, logs, model output and agent output as untrusted. Validate structured arguments and audit writes/destructive operations.

## 8. Architecture decision gate

Before choosing stack, answer: local-first or hosted; first-class agent host; real concurrent tasks/agent runs; data sensitivity/encryption; validated first workflow; integration needs; scripture content rights; recovery and deployment constraints. Do not introduce microservices, queues, event buses, vector databases or orchestration frameworks without evidence.


## 9. Protection & Resilience context

The Protection context stores protected-interest references, owner/steward, authority basis, consent status, scope and exclusions, threat model, evidence references, planned controls, prohibited side effects, verification/recovery plan, approval record and residual risks. It is the policy boundary inherited by Mission Packs and child work orders.

Controls should be least-harmful, proportionate and reversible where practical. The architecture must separate passive observation, authorized testing, containment, remediation and production mutation. It must not enable unauthorized surveillance, intrusion, retaliation, coercion, evidence destruction or concealment of misconduct. Keep monitoring and security adapters disabled until explicit scope, permission and credentials are verified.
