# ANGELIC GATE — Ten Software Assurance Checkpoints

## 1. Purpose and distinction

ANGELIC GATE is the name of THE SUBJECT's ten software assurance checkpoints. It is a design label only.

The ten Angelic Duty records are a separate educational archive. No angel is a software agent, gate operator, reviewer, process or service. These checkpoints do not simulate, represent, command or perform angelic duties.

## 2. Checkpoints

| ID | Checkpoint | Required review |
|---|---|---|
| AG-01 | Source Integrity | Provenance, exact locator, edition, date and rights |
| AG-02 | Truth Assurance | Accuracy, quotation fidelity, uncertainty and unsupported claims |
| AG-03 | AMANAH & Authority | Owner, scope, permissions, delegation and approvals |
| AG-04 | Fairness & Adl | Bias, consistency, proportionality and fair treatment |
| AG-05 | Rahmah & Human Impact | Dignity, accessibility, user impact and public benefit |
| AG-06 | Privacy Protection | Data minimization, consent, access, retention and exposure |
| AG-07 | Safety & Misuse | Foreseeable misuse, harmful consequences and mitigations |
| AG-08 | Security & Reliability | Trust boundaries, authentication, authorization, dependencies and failure modes |
| AG-09 | Recovery & Reversibility | Backup, rollback, restore, deletion and reversibility |
| AG-10 | Accountability & Release | Acceptance, audit trail, independent review, human approval and delivery readiness |

## 3. Results and evidence

- `PASS`: a reviewer records non-empty evidence that meets the checkpoint.
- `CONDITIONAL`: a reviewer records non-empty evidence, a mitigation/disposition, and an explicit approved disposition authority record.
- `FAIL`: a reviewer records non-empty evidence, at least one finding reference, and a disposition.
- `BLOCKED`: record a non-empty block reason; available evidence may be attached, but the status is not a review pass.
- `NOT_APPLICABLE`: a reviewer records a non-empty rationale explaining why the checkpoint is genuinely irrelevant.

Every evaluation names an accountable gate owner and timestamp. A reviewer is required for PASS, CONDITIONAL, FAIL, and NOT_APPLICABLE. Where the final verifier must be independent, compare the actual reviewer identity with the owner/authorizer in the runtime or signed review record; JSON Schema only validates field shape and cannot establish real-world identity or independence. “Not checked” is not PASS.

## 4. Severity and completion

- P0 blocks completion and delivery.
- P1 must be fixed or explicitly accepted by an authorized owner with rationale, compensating controls and residual risk.
- P2/P3 are fixed or deferred with owner, reason and follow-up.

A weighted score cannot override a P0. Green CI does not override a failed security or human-approval gate. Production mutation, destructive data action, permission change, release or other high-impact action needs applicable human authorization.

## 5. Applicability profiles

MYLUFT selects gate depth based on data sensitivity, impact, environment, source type, risk and reversibility. Every checkpoint receives PASS, CONDITIONAL, FAIL, BLOCKED or justified NOT_APPLICABLE; it is never silently skipped.

## 6. Registry

Canonical definitions are in `data/angelic-gate-registry.json`. This document defines their software evaluation and evidence rules.


## 7. Protection doctrine alignment

The assurance checkpoints support the doctrine **SEEK & DESTROY — Protecting What Should Be Protected**. In particular:
- AG-03 confirms owner, authority, permission, consent and approved scope.
- AG-04 and AG-05 review fair treatment, human safety, dignity and foreseeable impact.
- AG-06 checks privacy and confidential data handling.
- AG-07 examines misuse and prohibited side effects.
- AG-08 verifies security and reliability controls.
- AG-09 checks recovery, reversibility and restoration.
- AG-10 verifies accountable approval, audit and delivery.

A protection claim must name its protected interest, scope, evidence and verification window. Passing gates does not prove zero risk. A critical unresolved threat, unauthorized action or unacceptable human-impact finding blocks completion. See `docs/13-PROTECTION-DOCTRINE.md`.
