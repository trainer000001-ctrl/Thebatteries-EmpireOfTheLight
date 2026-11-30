# The Batteries — Empire of the Light

**ROCKSOUL carries the vision. MYLUFT coordinates the work. Knowledge serves truth. Technology serves people.**

> RIOT IN THOUGHT. CHAOS IN EXPLORATION. AMANAH IN RESPONSIBILITY. IHSAN IN EXECUTION.

This is a blueprint-first repository for a human-directed product and AI-work organization.

## Start here

1. Open the repository in VS Code.
2. Read [AGENTS.md](AGENTS.md) and verify your local coding agent loaded it completely.
3. Read the [Empire Charter](docs/00-EMPIRE-CHARTER.md).
4. Read the [Product Blueprint](docs/01-PRODUCT-BLUEPRINT.md).
5. Read the [Orchestration Model](docs/02-ORCHESTRATION.md).
6. Read the [Knowledge Governance](docs/03-KNOWLEDGE-GOVERNANCE.md).
7. Read the [System Architecture](docs/05-SYSTEM-ARCHITECTURE.md), [Domain Model](docs/06-DOMAIN-MODEL.md), [Local Development](docs/07-LOCAL-DEVELOPMENT.md), and [Decision Records](docs/08-DECISIONS.md).
8. Follow the [Roadmap](docs/04-ROADMAP.md).

## Identity

- **ROCKSOUL:** human founder, vision owner, and accountable product steward.
- **MYLUFT:** user-defined AI coordinator persona with personal devotional significance to ROCKSOUL. MYLUFT is software, not Allah, a prophet, an angel, or a religious authority; it does not claim faith or worship.
- **Empire of the Light:** a technology and knowledge project, not a religion or religious authority.

## Religious knowledge boundary

The Qur'an is the primary scripture reference in the project's Islamic framing. Tawrah, Zabur, and Injil are respected as previous revelations and secondary historical/comparative references through the Qur'anic framework. Authentic Sunnah is a distinct Prophetic source, not a fifth revealed book. Prophets and angels are knowledge archives, never software workers. Asmaul Husna are names of Allah, never agent identities or attributes claimed by software.

## Product direction

The blueprint is stack-neutral. It covers the MYLUFT Command Center, project context, swarm orchestration, research, knowledge, product/architecture, evidence, and delivery. No framework, database, runtime, or deployment platform has been selected.

## Machine-readable registries

- `data/asmaul-husna-role-registry.json`: 99 functional role references across 11 teams.
- `data/prophetic-legacy.json`: commonly taught list of 25 prophets; not an exhaustive count of all prophets.
- `data/angelic-reference.json`: ten commonly taught angel references with evidence qualifications; none are agents.
- `data/scripture-register.json`: Qur'an-first priority, previous-revelation references, and separate Sunnah record.
- `schemas/`: agent work-order, task, and knowledge-source contracts.

## Current implementation status

Blueprint, docs, schemas, and registries exist. Application runtime, database, framework, agent host, and deployment stack remain undecided until inspected and approved through an ADR. The first application milestone is one verified vertical slice, not a large distributed platform.

## Validate

```bash
python3 scripts/validate_blueprint.py
```

The validator checks structure and source registries, not app runtime behavior, actual agent spawning, religious interpretation, or live TaskOS.
