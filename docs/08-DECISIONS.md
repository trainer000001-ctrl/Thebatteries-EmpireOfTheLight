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

## ADR-0005 — Full Batteries swarm is an explicit execution mode

- **Status:** Accepted as the canonical blueprint interpretation; runtime-dependent.
- **Decision:** THE SUBJECT supports two task execution modes: `STANDARD` and `FULL_BATTERIES_SWARM`. `STANDARD` is the default and uses a bounded number of actual Agent Runs appropriate to task scope and owner-approved budget; it does not have a ten-agent minimum. `FULL_BATTERIES_SWARM` must be explicitly selected and targets one MYLUFT coordinator plus at least ten actual primary Agent Runs when the host genuinely supports them and the owner-approved budget permits them.
- **Pack boundary:** GREENMAN and RAHMAH retain ten reusable role templates each. Pack membership and the full-swarm target do not prove that any worker was spawned. A standard task may select only the relevant role templates.
- **Unavailable capacity:** A required full swarm that cannot be spawned is reported as `SWARM_UNAVAILABLE`. Degraded execution requires explicit human-owner authorization and records requested, spawned, available and missing counts plus missing reviews.
- **Consequence:** Runtime capacity, actual run identities and budget must be measured and reported. Never fabricate a swarm or agent count.

## ADR-0006 — Religious source priority

- **Status:** Accepted for Islamic framing.
- **Decision:** Al-Qur'an is the primary scripture reference. Tawrah, Zabur, and Injil are previous-revelation references approached respectfully and comparatively through the Qur'anic framework. Authentic Sunnah is a separate Prophetic source, not a fifth revealed book.
- **Consequence:** Records preserve source type, exact locator, authenticity/review status, and interpretive disagreements.

## ADR-0007 — THE SUBJECT is the complete system identity

- **Status:** Accepted for system blueprint.
- **Decision:** THE SUBJECT is the complete system; SUBJECT IN FOCUS is the individual mission target. ROCKSOUL, EMPIRE OF THE LIGHT, MYLUFT, MOONWITNESS and THE BATTERIES are collaborative pillars.
- **Reason:** Keep system identity, governance, orchestration, knowledge and work target distinct.

## ADR-0008 — Mission Packs and bounded recursive delegation

- **Status:** Accepted as blueprint policy.
- **Decision:** MYLUFT selects versioned Mission Packs such as GREENMAN and RAHMAH. A parent may request up to ten direct child slots; MYLUFT authorizes every spawn. Default child delegation depth is two levels below a primary worker, subject to global host and owner-approved budgets.
- **Boundary:** Per-parent maximum is a ceiling, not a spawn quota. Actual Agent Runs require host evidence.

## ADR-0009 — Archive callsigns are non-canonical index labels

- **Status:** Accepted as archive convention.
- **Decision:** The 25 Prophetic Legacy and 10 Angelic Duty records may carry internal callsigns for navigation only.
- **Boundary:** Callsigns do not replace religious names, define attributes, or become AI identities. No prophet or angel is spawnable or impersonated.

## ADR-0010 — ANGELIC GATE is a software assurance framework

- **Status:** Accepted as blueprint policy.
- **Decision:** Ten AG checkpoints evaluate source integrity, truth, authority, fairness, human impact, privacy, misuse, security, recovery and release accountability.
- **Boundary:** The checkpoint system is distinct from the ten-record Angelic Duty archive and does not simulate angels.

## ADR-0011 — Four-scripture gateway is source-aware and rights-aware

- **Status:** Accepted as blueprint policy.
- **Decision:** Qur'an is primary in the system's Islamic framing; Tawrah, Zabur and Injil are previous-revelation references studied through distinctly labelled textual witnesses. Sunnah is separate from the four books.
- **Boundary:** Modern Torah/Pentateuch, Psalms/Tehillim and canonical Gospel editions are not asserted to be exact original revelations. Text is retrieved from providers only with edition and rights metadata. No full corpus is copied by default.

## ADR-0012 — Scripture provider adapters are planned, not yet connected

- **Status:** Accepted as implementation truth.
- **Decision:** Catalog Quran Foundation, Tanzil, Sefaria and eBible/World English Bible guidance with proposed adapter contracts.
- **Consequence:** Provider access, credentials, quotas, exact terms and runtime behavior must be verified during implementation. Do not claim a live connector exists.


## ADR-0013 — Protection-first SEEK & DESTROY doctrine

- **Status:** Accepted for the system blueprint.
- **Decision:** THE SUBJECT mission is “SEEK & DESTROY — Protecting What Should Be Protected.” Protection is the outcome; SEEK & DESTROY is the disciplined method for identifying legitimate interests, discovering/exposing threats, dismantling harmful mechanisms within authorized scope, restoring assets, and verifying safeguards.
- **Controls:** Protection Cases record owner/steward, authority, consent, scope, evidence-backed threat model, least-harmful controls, side effects, verification, recovery, approvals and residual risk.
- **Boundary:** Protection is not concealment, retaliation, intrusion, unauthorized surveillance, coercion, unlawful censorship, sabotage or destruction of evidence. Legitimate audit, reporting, criticism and due process remain protected.
- **Consequence:** Add a Protection & Resilience domain, data registry and schema. Runtime threat detection/response is not claimed implemented.
