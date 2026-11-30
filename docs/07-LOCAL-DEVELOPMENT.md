# Local Development and VS Code Workflow

## 1. Open the repository

1. Clone the repository from its GitHub page.
2. Open the repository root in VS Code.
3. Open `AGENTS.md` and verify the chosen agent host actually loaded it in full.
4. Read `README.md`, the Empire Charter, Product Blueprint, Orchestration, and task-relevant docs.
5. Inspect Git status, branch, remotes, dirty/untracked files, and local tool versions before writing.

## 2. Agent-host portability

Root `AGENTS.md` is the portable instruction source. Hosts may have different discovery and precedence rules. Configure a host only through its own supported mechanism; do not add vendor-specific settings until chosen by the owner.

Instructions do not create agent-spawn capability, credentials, network access, daemons, TaskOS, or CI. Verify each capability before claiming it exists.

## 3. TaskOS / Observatory

If the active workspace provides `plan-taskos` and its canonical skill, follow the TaskOS preflight and recovery protocol in root `AGENTS.md`. Verify installed CLI version and `--help` before running commands.

Known workspace commands to verify before use:

```bash
plan-taskos serve --daemon --if-not-running
plan-taskos reindex
plan-taskos status <plan-id>
plan-taskos next <plan-id> --claim --agent <name> --session <id>
plan-taskos swarm status
plan-taskos doctor
```

Do not start duplicate Observatory instances. If the configured port is occupied, inspect process identity and service health; never kill an unknown process. If TaskOS is absent, report the capability gap and apply the approved degraded-mode rules in root AGENTS.

## 4. Validate the blueprint

No application runtime exists yet. Run the standard-library validator:

```bash
python3 scripts/validate_blueprint.py
```

This checks documentation links, JSON parsing, role numbering and counts, team counts, religious reference counts, Qur'an-first priority, and non-agent boundaries. It does not test application behavior, host spawning, religious interpretation, live TaskOS, or CI integration.

## 5. First implementation task

Begin with repository/schema validation and a validated user workflow. Do not select a framework, database, or runtime before the context/research/ADR gate.

## 6. Git delivery

Follow root `AGENTS.md`. Discover actual default/working branches, remote, ownership, and branch protection from live settings. Do not assume a branch name. Preserve dirty baseline, commit only task-owned changes atomically, push non-force to the authorized working branch, monitor exact-SHA CI, and report the actual state.
