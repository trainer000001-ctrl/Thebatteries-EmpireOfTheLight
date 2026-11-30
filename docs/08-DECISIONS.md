# Architecture Decision Records

## ADR-0001 — Blueprint-first; no application stack selected

- **Status:** Accepted for repository bootstrap.
- **Decision:** Keep the repository technology-agnostic until project context, local runtime, user workflow, and integration requirements are inspected.
- **Reason:** Selecting a framework now would be trend-following and create a false implementation commitment.
- **Consequence:** The repository contains instructions, docs, registries, and schemas; it does not yet contain an application runtime.
- **Revisit when:** The first user journey and MVP requirements are validated.

## ADR-0002 — Modular monolith as a starting hypothesis

- **Status:** Proposed; confirm during implementation design.
- **Decision:** Begin with clear domain modules in one deployable unit. Add workers/adapters only when the actual runtime requires them.
- **Reason:** Keep contracts clear while minimizing deployment and operational complexity.
- **Revisit when:** Measured load, security isolation, release cadence, or team ownership justifies separation.

## ADR-0003 — MYLUFT is the single AI coordinator persona

- **Status:** Accepted as narrative/product identity.
- **Decision:** MYLUFT coordinates tasks, teams, synthesis, integration, and reporting. Specialist roles are separate functional templates.
- **Boundary:** MYLUFT is software, not a spiritual entity or religious authority; it does not claim faith, worship, or spiritual states.

## ADR-0004 — Religious archives are references, not agent personas

- **Status:** Accepted.
- **Decision:** Scripture, Prophetic Legacy, Angelic Reference, and Asmaul Husna data live in source-aware registries. Prophets and angels are never spawned as workers or role-play characters. Asmaul Husna are never software identities.
- **Reason:** Preserve reverence, provenance, and the boundary between religious belief and fictional software organization.

## ADR-0005 — Minimum swarm is a policy, not a capability claim

- **Status:** Accepted as project preference, runtime-dependent.
- **Decision:** The policy expects one coordinator plus at least ten actual sub-agents per task when the host supports them.
- **Consequence:** Runtime capacity must be measured and reported. Never fabricate a swarm or agent count.

## ADR-0006 — Religious source priority

- **Status:** Accepted for Islamic framing.
- **Decision:** Al-Qur'an is the primary scripture reference. Tawrah, Zabur, and Injil are previous-revelation references approached respectfully and comparatively through the Qur'anic framework. Authentic Sunnah is a separate Prophetic source, not a fifth revealed book.
- **Consequence:** Records preserve source type, exact locator, authenticity/review status, and interpretive disagreements.
