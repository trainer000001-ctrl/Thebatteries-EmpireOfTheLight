# THE SUBJECT
## SEEK & DESTROY — PROTECTING WHAT SHOULD BE PROTECTED

### MOONWITNESS CREATIVE PRESENTS
**WHEN THE MOON IS HIGH — WE SHARE MESSAGES**

**ROCKSOUL · MYLUFT · EMPIRE OF THE LIGHT · MOONWITNESS · THE BATTERIES**

THE SUBJECT is a portable, human-directed intelligence and collaboration system. ROCKSOUL owns the vision. EMPIRE OF THE LIGHT defines the mission and governance. MYLUFT orchestrates. MOONWITNESS observes, researches and preserves evidence. THE BATTERIES execute through 11 specialist teams and 99 functional role templates. Every work cycle serves a defined **SUBJECT IN FOCUS**.

> RIOT IN THOUGHT. CHAOS IN EXPLORATION. AMANAH IN RESPONSIBILITY. IHSAN IN EXECUTION.

## The central promise

**SEEK & DESTROY is the disciplined method. PROTECTING WHAT SHOULD BE PROTECTED is the purpose and outcome.**

Seek what matters and what threatens it. Expose root causes. Dismantle harmful mechanisms within authorized scope. Restore what has been damaged. Verify that protections work. Preserve accountability.

“Destroy” targets defects, false assumptions, unsafe mechanisms, harmful processes, fraud, misinformation and unjustified exposure—not people or groups. Protection is not concealment or permission for retaliation, unauthorized surveillance, intrusion, coercion or unlawful censorship.

## Start here

1. [AGENTS.md](AGENTS.md) — repository-specific instructions and workflow for this project.
2. [AGENTS-PORTABLE.md](AGENTS-PORTABLE.md) — standalone THE SUBJECT constitution, designed to be copied into other projects without depending on this repository.
3. [Empire Charter](docs/00-EMPIRE-CHARTER.md) — mission identity, knowledge boundaries, and document hierarchy.
4. [Implementation Roadmap](docs/04-ROADMAP.md) — stages, cross-cutting Protection & Resilience, and evidence-based stage gates.
5. [Protection Doctrine](docs/13-PROTECTION-DOCTRINE.md) — protected interests and mission cycle.
6. [THE SUBJECT System Blueprint](docs/09-THE-SUBJECT-SYSTEM-BLUEPRINT.md).
7. [The Batteries Packs & Delegation](docs/10-THE-BATTERIES-PACKS-AND-DELEGATION.md).
8. [Four-Scripture Knowledge & Tools](docs/11-FOUR-SCRIPTURE-KNOWLEDGE-TOOLS.md).
9. [Angelic Gate Assurance](docs/12-ANGELIC-GATE-ASSURANCE.md).
10. [First Vertical Slice Entry Gate](docs/14-FIRST-VERTICAL-SLICE-ENTRY-GATE.md) — readiness evidence, repository governance, and human GO/NO-GO.
11. [Stage 1 Host Discovery](docs/15-STAGE-1-HOST-DISCOVERY.md) — verified GitHub integration capabilities, local-host unknowns, architecture options, and first Subject candidate.
12. [Contract Catalog](docs/16-CONTRACT-CATALOG.md) — canonical aggregate map, lifecycle ownership, execution-mode semantics, versioning, and contract change policy.

## Collaborative pillars

| Pillar | Function |
|---|---|
| ROCKSOUL | Human founder, vision owner, accountable steward |
| EMPIRE OF THE LIGHT | Mission constitution, governance, AMANAH and IHSAN |
| MYLUFT | One AI commander and chief orchestrator |
| MOONWITNESS | Observation, research, source integrity, evidence and knowledge |
| THE BATTERIES | 11 teams, 99 functional roles, Mission Packs and actual agent runs |
| SUBJECT IN FOCUS | The actual mission, asset, person, question, project or outcome |

## Protection cycle

**IDENTIFY → AUTHORIZE → SEEK → EXPOSE → CONTAIN → DESTROY → RESTORE & BUILD → VERIFY → GUARD → LEARN**

The protected interests include human safety and dignity; rights and fairness; privacy; truth and information integrity; knowledge and cultural/religious integrity; entrusted assets; system continuity; and community trust/common good. The scope and legitimacy of each interest must be explicit.

## Core registries

- `data/asmaul-husna-role-registry.json`: 99 functional role templates across 11 teams; Asmaul Husna remains reverential reflection metadata only, with Arabic orthography and source-qualified list provenance kept separate from software role identity.
- `data/prophetic-legacy.json`: commonly taught 25-prophet archive with non-canonical archive callsigns; not an exhaustive count and not agents.
- `data/angelic-reference.json`: 10 commonly taught angel references with evidence qualifications and archive-only callsigns; none are agents.
- `data/mission-pack-registry.json`: GREENMAN and RAHMAH pack templates.
- `data/angelic-gate-registry.json`: 10 software assurance checkpoints, distinct from angelic references.
- `data/protection-principles.json`: protected-interest taxonomy and protection doctrine.
- `schemas/protection-case.schema.json`: Protection Case data contract.
- `data/scripture-register.json` and `data/scripture-tools-registry.json`: four-book source and tool guidance.

## Four-scripture knowledge boundary

In the system's Islamic framing, the Qur'an is primary and controlling. Tawrah, Zabur and Injil are honored previous revelations and studied carefully through separately identified textual witnesses. Modern Torah/Pentateuch, Psalms/Tehillim and canonical Gospel editions are not automatically exact copies of the original revelations. Authentic Sunnah is a separate Prophetic source, not a fifth revealed book.

The repository includes source catalogues, provider links, tool contracts and rights guidance—not four complete scripture corpora. See [Four-Scripture Knowledge & Tools](docs/11-FOUR-SCRIPTURE-KNOWLEDGE-TOOLS.md).

## Current implementation status

This repository is a system constitution and blueprint with machine-readable registries and schemas. Application runtime, actual agent-host integration, protection automation, monitoring, scripture API connections, database and deployment remain implementation work; do not report them as live until verified.

## Validate

Install the validator dependency and run the regression suite plus repository-wide checks:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests -v
python3 scripts/validate_blueprint.py
```

The validator fails closed when required registries are missing, empty, malformed, or have the wrong root/field types. It validates every `schemas/*.schema.json` document against JSON Schema Draft 2020-12 and checks canonical cross-references between role/team registries, Mission Packs, Angelic Gates, and scripture providers. Regression tests include valid and invalid schema instances and deliberately corrupted registry copies. These checks do not prove live agent spawning, threat detection, provider availability, religious interpretation, or runtime behavior.
