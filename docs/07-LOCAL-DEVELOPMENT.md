# THE SUBJECT — Local Development & Host Workflow

## 1. Open and inspect

1. Clone the repository and open its root in the chosen editor.
2. Read AGENTS.md and verify the host loaded it fully.
3. Read README and the system blueprint.
4. Inspect repository status, existing local changes, manifests, tools, tests and CI.
5. Preserve dirty/untracked user work.

## 2. Host portability

THE SUBJECT policy is host-neutral Markdown. Each coding agent has its own instruction discovery, precedence, context-size and sub-agent capabilities. Verify these from the actual host. Do not assume that every host reads AGENTS.md or supports the same spawn controls.

## 3. Runtime capability discovery

Verify:
- agent spawn/message/wait/interrupt/status;
- real concurrency and child delegation support;
- terminal/filesystem/network/sandbox access;
- task tracker and canonical task lifecycle;
- Git provider, remotes, branches and CI;
- research and scripture provider access;
- permissions, secrets and approval boundaries.

TaskOS/Observatory or another task system may be used when installed and authorized; no tool or CLI is universal.

## 4. Scripture gateway setup

Read docs/11-FOUR-SCRIPTURE-KNOWLEDGE-TOOLS.md and inspect data/scripture-tools-registry.json. No provider credential belongs in source control. Verify API terms, exact edition, license and retrieval limits before integration. Keep provider adapters separate and label textual witnesses carefully.

## 5. Validate the blueprint

Run:

```bash
python3 scripts/validate_blueprint.py
```

The validator checks required files, registry invariants, portable-constitution completeness and registry parity, repository-local Markdown links, and Protection Case contracts. It does not prove provider connectivity, actual agent spawning, religious interpretation, or production behavior.

## 6. First implementation task

Build one end-to-end Subject Cycle:
- Subject intake and Subject Brief;
- host capability discovery;
- GREENMAN or RAHMAH Pack selection;
- work orders and DAG;
- actual Agent Run ledger;
- MYLUFT-authorized child delegation;
- critic, verifier and applicable Angelic Gate results;
- human approval and delivery;
- Moonwitness evidence/learning archive.

## 7. Git delivery

Inspect branch, remotes, status and diff. Stage only owned paths. Run local checks; make atomic commits; push non-force to the verified authorized branch; monitor exact-SHA CI. Follow actual repository rules for merge, release and deployment.


## 8. Protection Doctrine

For security, privacy, production, data, asset, incident, or materially protective work, read `docs/13-PROTECTION-DOCTRINE.md` and inspect the Protection Case schema/registry. Verify authority, consent, scope, evidence, safeguards, recovery and required approvals before action. In another project where these assets are absent, apply the self-contained Protection Preflight rules in AGENTS.md; do not assume the original THE SUBJECT runtime or providers exist.
