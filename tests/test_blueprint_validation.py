"""Regression tests for THE SUBJECT blueprint validation.

Tests operate on disposable repository copies when exercising the CLI so that
intentional corruption never touches canonical files.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = REPO_ROOT / "schemas"


def schema_samples():
    members = [
        {
            "role_number": number,
            "role_id": f"ROLE_{number}",
            "functional_title": f"Role {number}",
            "team_id": f"T{((number - 1) // 9) + 1:02d}",
            "assignment": "Perform a bounded, independently verifiable task.",
        }
        for number in range(1, 11)
    ]
    return {
        "asmaul-husna-role-registry.schema.json": json.loads(
            (REPO_ROOT / "data/asmaul-husna-role-registry.json").read_text(encoding="utf-8")
        ),
        "agent-work-order.schema.json": {
            "work_order_id": "WO-1",
            "task_id": "TASK-1",
            "role_id": "ROBUSTNESS_ENGINEER",
            "team_id": "T06",
            "accountable_owner_id": "MYLUFT",
            "objective": "Complete a bounded validation task.",
            "scope": {"include": ["scripts/"], "exclude": ["secrets/"]},
            "acceptance_criteria": ["All checks pass."],
            "evidence_required": ["Test output."],
            "actual_agent_run_id": None,
            "status": "READY"
        },
        "agent-run.schema.json": {
            "agent_run_id": "RUN-LEDGER-1",
            "task_id": "TASK-1",
            "work_order_id": "WO-1",
            "role_id": "ROBUSTNESS_ENGINEER",
            "status": "COMPLETED",
            "spawn_evidence": {
                "host_provider": "verified-host",
                "host_run_id": "host-run-123",
                "observed_at": "2026-01-01T00:00:00Z"
            },
            "started_at": "2026-01-01T00:01:00Z",
            "ended_at": "2026-01-01T00:05:00Z",
            "outputs": [{"output_id": "OUT-1", "description": "Validation report"}]
        },
        "delegation-request.schema.json": {
            "delegation_id": "DEL-1",
            "task_id": "TASK-1",
            "parent_agent_run_id": "RUN-PARENT",
            "requested_role_id": "TRUTH_VERIFIER",
            "objective": "Independently verify the output.",
            "reason": "The builder cannot verify its own work.",
            "scope": {"include": ["reports/"], "exclude": ["secrets/"]},
            "dependency_ids": ["TASK-1"],
            "requested_child_depth": 1,
            "allowed_tools": ["read_files", "run_tests"],
            "acceptance_criteria": ["Findings are evidence-backed."],
            "evidence_required": ["Verification report."],
            "resource_budget": {"time_limit_seconds": 300, "tool_call_limit": 20},
            "status": "REQUESTED",
            "requested_at": "2026-01-01T00:00:00Z"
        },
        "task.schema.json": {
            "task_id": "TASK-1",
            "subject_id": "SUBJECT-1",
            "subject_brief_id": "BRIEF-1",
            "title": "Validate source references",
            "status": "READY",
            "owner": "myluft",
            "risk_level": "LOW",
            "execution_mode": "STANDARD",
            "minimum_primary_actual_runs": 0,
            "acceptance_criteria": ["All references resolve."],
            "critic_finding_ids": [],
            "verification_run_ids": [],
            "evidence_record_ids": [],
            "work_order_ids": [],
            "agent_run_ids": [],
        },
        "subject.schema.json": {
            "subject_id": "SUBJECT-1",
            "name": "Contract integrity review",
            "subject_type": "project",
            "intent": "Resolve model contract ambiguity.",
            "owner_id": "human-owner",
            "status": "INTAKE",
            "desired_outcome": "Consistent validated contracts.",
            "risk_level": "LOW"
        },
        "critic-finding.schema.json": {
            "finding_id": "F-1",
            "task_id": "TASK-1",
            "severity": "P2",
            "summary": "A contract field is underspecified.",
            "affected_scope": {"include": ["schemas/task.schema.json"], "exclude": ["runtime/"]},
            "evidence_refs": ["EV-1"],
            "recommended_fix": "Document the field and add a schema constraint.",
            "owner": "contract-owner",
            "status": "OPEN"
        },
        "verification-run.schema.json": {
            "verification_run_id": "VERIFY-1",
            "target_type": "TASK",
            "target_id": "TASK-1",
            "command": ["python3", "-m", "unittest", "discover", "-s", "tests"],
            "environment": {"platform": "ubuntu-latest", "runtime": "CPython", "runtime_version": "3.12"},
            "commit_sha": "0123456789abcdef0123456789abcdef01234567",
            "status": "PASS",
            "started_at": "2026-01-01T00:00:00Z",
            "completed_at": "2026-01-01T00:01:00Z",
            "evidence_refs": ["CI-LOG-1"],
            "summary": "All regression tests passed."
        },
        "delivery-record.schema.json": {
            "delivery_id": "DELIVERY-1",
            "task_id": "TASK-1",
            "commit_sha": "0123456789abcdef0123456789abcdef01234567",
            "remote": "origin",
            "remote_url": "https://github.com/example/project.git",
            "branch": "main",
            "push_status": "PUSHED",
            "pushed_at": "2026-01-01T00:02:00Z",
            "ci_state": "PASS",
            "ci_workflow_url": "https://github.com/example/project/actions/runs/1",
            "ci_verified_at": "2026-01-01T00:03:00Z",
            "recorded_at": "2026-01-01T00:03:00Z"
        },
        "knowledge-source.schema.json": {
            "source_id": "SRC-1",
            "source_type": "repository",
            "version": 1,
            "created_by": "research-agent",
            "created_at": "2026-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z",
            "title": "Example repository",
            "publisher": "GitHub",
            "locator": "README.md",
            "url": "https://github.com/example/project",
            "retrieved_at": "2026-01-01T00:00:00Z",
            "rights_status": "UNKNOWN",
            "intended_uses": ["metadata_cataloguing", "citation"],
            "status": "VERIFIED",
            "checked_at": "2026-01-01T00:01:00Z",
            "reviewed_by": "research-reviewer",
            "review_note": "Repository identity and locator were checked."
        },
        "evidence-record.schema.json": {
            "evidence_id": "EV-1",
            "claim": "The README identifies the repository's setup instructions.",
            "evidence_kind": "document_reference",
            "relation_to_claim": "SUPPORTS",
            "source_id": "SRC-1",
            "locator": "README.md#installation",
            "confidence": 0.95,
            "limitations": ["Only the README section was inspected."],
            "review_status": "VERIFIED",
            "created_by": "research-agent",
            "created_at": "2026-01-01T00:02:00Z",
            "version": 1,
            "reviewed_by": "independent-reviewer",
            "reviewed_at": "2026-01-01T00:03:00Z",
            "review_note": "The claim is narrowly supported by the referenced section."
        },
        "knowledge-record.schema.json": {
            "knowledge_id": "KN-1",
            "category": "technical_reference",
            "identifier": "repository-installation",
            "title": "Repository installation reference",
            "content_or_summary": "The repository README contains installation instructions.",
            "provenance_kind": "source_based",
            "source_record_ids": ["SRC-1"],
            "evidence_record_ids": ["EV-1"],
            "review_status": "VERIFIED",
            "version": 1,
            "created_by": "knowledge-curator",
            "created_at": "2026-01-01T00:04:00Z",
            "updated_at": "2026-01-01T00:04:00Z",
            "reviewed_by": "independent-reviewer",
            "reviewed_at": "2026-01-01T00:05:00Z",
            "review_note": "Summary matches the source-backed evidence."
        },

        "subject-brief.schema.json": {
            "subject_brief_id": "BRIEF-1",
            "subject_id": "SUBJECT-1",
            "title": "Example subject",
            "subject_type": "problem",
            "intent": "Verify contract integrity.",
            "desired_outcome": "A reproducible validation result.",
            "owner": "human-owner",
            "scope": {"include": ["schemas/"], "exclude": ["runtime/"]},
            "acceptance_criteria": ["The schema checks pass."],
            "decision_authority": ["human-owner"],
            "risk_level": "LOW",
            "status": "DRAFT",
            "created_at": "2026-01-01T00:00:00Z",
            "version": 1,
        },
        "mission-pack.schema.json": {
            "pack_id": "SAMPLE",
            "version": "1.0.0",
            "title": "Sample Pack",
            "mission_profile": "Schema fixture only.",
            "coordinator": "MYLUFT",
            "full_swarm_minimum_primary_workers": 10,
            "members": members,
        },
        "gate-evaluation.schema.json": {
            "evaluation_id": "EVAL-1",
            "subject_id": "SUBJECT-1",
            "gate_id": "AG-01",
            "status": "PASS",
            "owner": "gate-owner",
            "reviewer": "independent-reviewer",
            "evidence": ["Verified source record."],
            "evaluated_at": "2026-01-01T00:00:00Z",
        },
        "protection-case.schema.json": {
            "case_id": "CASE-1",
            "subject_id": "SUBJECT-1",
            "title": "Example protection case",
            "status": "DRAFT",
        },
    }


class BlueprintValidatorRegressionTests(unittest.TestCase):
    def run_in_sandbox(self, mutate=None):
        with tempfile.TemporaryDirectory(prefix="the-subject-validator-") as tmp:
            sandbox = Path(tmp) / "repo"
            shutil.copytree(
                REPO_ROOT,
                sandbox,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"),
            )
            if mutate:
                mutate(sandbox)
            result = subprocess.run(
                [sys.executable, str(sandbox / "scripts" / "validate_blueprint.py")],
                cwd=sandbox,
                capture_output=True,
                text=True,
                check=False,
            )
            return result

    def test_asmaul_husna_48_and_65_keep_distinct_arabic_forms_without_renumbering(self):
        registry = json.loads((REPO_ROOT / "data/asmaul-husna-role-registry.json").read_text(encoding="utf-8"))
        by_number = {role["number"]: role for role in registry["roles"]}
        role48 = by_number[48]
        role65 = by_number[65]
        self.assertEqual(role48["transliteration"], "Al-Majid")
        self.assertEqual(role65["transliteration"], "Al-Majid")
        self.assertEqual(role48["functional_role_id"], "CRAFTSMANSHIP_CRITIC")
        self.assertEqual(role65["functional_role_id"], "INFORMATION_QUALITY_ANALYST")
        self.assertEqual(role48["reference_metadata"]["arabic_script"], "الْمَجِيدُ")
        self.assertEqual(role65["reference_metadata"]["arabic_script"], "الْمَاجِدُ")
        self.assertEqual(role48["reference_metadata"]["precision_transliteration"], "Al-Majīd")
        self.assertEqual(role65["reference_metadata"]["precision_transliteration"], "Al-Mājid")

    def test_every_asmaul_husna_role_has_provenance_metadata(self):
        registry = json.loads((REPO_ROOT / "data/asmaul-husna-role-registry.json").read_text(encoding="utf-8"))
        schema = json.loads((SCHEMA_DIR / "asmaul-husna-role-registry.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        validator.validate(registry)
        broken = json.loads(json.dumps(registry))
        broken["roles"][0].pop("reference_metadata")
        with self.assertRaises(ValidationError):
            validator.validate(broken)

    def test_reference_metadata_does_not_change_role_canon_or_portable_index(self):
        registry = json.loads((REPO_ROOT / "data/asmaul-husna-role-registry.json").read_text(encoding="utf-8"))
        portable = (REPO_ROOT / "AGENTS-PORTABLE.md").read_text(encoding="utf-8")
        for number in (48, 65):
            role = next(item for item in registry["roles"] if item["number"] == number)
            expected = "#" + str(number).zfill(2) + " " + role["transliteration"] + " — " + role["functional_title"]
            self.assertIn(expected, portable)
        self.assertEqual(len(registry["roles"]), 99)
        self.assertEqual([r["number"] for r in registry["roles"]], list(range(1, 100)))

    def test_first_vertical_slice_entry_gate_requires_human_go_no_go_and_repository_controls(self):
        document = (REPO_ROOT / "docs/14-FIRST-VERTICAL-SLICE-ENTRY-GATE.md").read_text(encoding="utf-8")
        self.assertIn("NO-GO — OWNER ACTION REQUIRED", document)
        self.assertIn("First Vertical Slice GO / NO-GO checklist", document)
        self.assertIn("Require a pull request before merging", document)
        self.assertIn("Require the Blueprint validation workflow", document)
        self.assertIn("FULL_BATTERIES_SWARM", document)
        self.assertIn("First Subject in Focus", document)
        self.assertIn("does not sign a GO on the owner's behalf", document)

    def test_current_repository_passes(self):
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "validate_blueprint.py")],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_all_schema_documents_are_draft_2020_12_valid(self):
        schema_files = sorted(SCHEMA_DIR.glob("*.schema.json"))
        self.assertTrue(schema_files, "No schema files were found")
        for path in schema_files:
            with self.subTest(schema=path.name):
                schema = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(schema.get("$schema"), "https://json-schema.org/draft/2020-12/schema")
                Draft202012Validator.check_schema(schema)

    def test_every_domain_schema_has_valid_and_invalid_fixture(self):
        samples = schema_samples()
        schema_files = sorted(SCHEMA_DIR.glob("*.schema.json"))
        self.assertEqual(set(samples), {path.name for path in schema_files})
        for path in schema_files:
            with self.subTest(schema=path.name):
                schema = json.loads(path.read_text(encoding="utf-8"))
                validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
                sample = samples[path.name]
                validator.validate(sample)
                invalid = dict(sample)
                invalid.pop(schema["required"][0])
                with self.assertRaises(ValidationError):
                    validator.validate(invalid)

    def load_schema(self, name):
        return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))

    def test_protected_case_requires_evidence_applied_controls_and_pass_verification(self):
        schema = self.load_schema("protection-case.schema.json")
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        protected = {
            "case_id": "CASE-2",
            "subject_id": "SUBJECT-2",
            "title": "Verified protection",
            "status": "PROTECTED",
            "owner_or_steward": "asset-owner",
            "protected_interests": ["information integrity"],
            "authority_basis": "Owner authorization record AUTH-2",
            "consent_status": "OBTAINED",
            "risk_level": "LOW",
            "scope": {"include": ["owned-repository/"], "exclude": ["third-party-systems/"]},
            "threat_model": [{"threat_id": "TH-1", "description": "Unauthorized file modification", "likelihood": "LOW", "impact": "MEDIUM"}],
            "evidence_refs": ["EV-1"],
            "planned_controls": ["Enable branch protection"],
            "applied_controls": ["Branch protection enabled"],
            "prohibited_side_effects": ["No access to third-party systems"],
            "verification_plan": ["Review protected branch settings"],
            "recovery_plan": ["Revert the configuration change"],
            "approval_requirement": {"decision": "NOT_REQUIRED_WITH_BASIS", "basis": "Read-only repository configuration with no material rights or production impact", "assessed_by": "owner", "assessed_at": "2026-01-01T00:00:00Z"},
            "verification_result": {"outcome": "PASS", "verified_by": "independent-reviewer", "verified_at": "2026-01-02T00:00:00Z", "evidence_refs": ["VERIFY-1"]},
            "residual_risk_statement": "Residual risks were reviewed for this scope; this is not a zero-risk claim.",
            "residual_risks": ["Provider-side misconfiguration remains outside this repository's verification scope."],
            "review_due_at": "2026-06-01T00:00:00Z"
        }
        validator.validate(protected)
        for mutation in (
            lambda item: item.pop("evidence_refs"),
            lambda item: item.pop("applied_controls"),
            lambda item: item["verification_result"].update({"outcome": "PARTIAL"}),
            lambda item: item.pop("residual_risk_statement"),
        ):
            broken = json.loads(json.dumps(protected))
            mutation(broken)
            with self.assertRaises(ValidationError):
                validator.validate(broken)

    def test_high_impact_protection_case_requires_approved_human_decision(self):
        schema = self.load_schema("protection-case.schema.json")
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        case = {
            "case_id": "CASE-3",
            "subject_id": "SUBJECT-3",
            "title": "Production change",
            "status": "AUTHORIZED",
            "owner_or_steward": "service-owner",
            "protected_interests": ["service continuity"],
            "authority_basis": "Change request CR-3",
            "consent_status": "OBTAINED",
            "risk_level": "HIGH",
            "scope": {"include": ["owned-production-service"], "exclude": ["unrelated-systems"]},
            "threat_model": [{"threat_id": "TH-2", "description": "Service outage risk", "likelihood": "MEDIUM", "impact": "HIGH"}],
            "evidence_refs": ["EV-2"],
            "planned_controls": ["Approved rollback-ready mitigation"],
            "prohibited_side_effects": ["No unrelated service mutation"],
            "verification_plan": ["Run approved health checks"],
            "recovery_plan": ["Execute documented rollback"],
            "approval_requirement": {"decision": "HUMAN_APPROVAL_REQUIRED", "basis": "Production change requires accountable human approval", "assessed_by": "MYLUFT", "assessed_at": "2026-01-01T00:00:00Z"}
        }
        with self.assertRaises(ValidationError):
            validator.validate(case)
        case["approval_record"] = [{"approver": "authorized-owner", "decision": "APPROVED", "timestamp": "2026-01-01T01:00:00Z"}]
        validator.validate(case)

    def test_not_required_approval_must_have_a_basis(self):
        schema = self.load_schema("protection-case.schema.json")
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        case = {
            "case_id": "CASE-4",
            "subject_id": "SUBJECT-4",
            "title": "Low-risk review",
            "status": "AUTHORIZED",
            "owner_or_steward": "repo-owner",
            "protected_interests": ["information integrity"],
            "authority_basis": "Repository owner requested passive review",
            "consent_status": "OBTAINED",
            "risk_level": "LOW",
            "scope": {"include": ["repository metadata"], "exclude": ["third-party accounts"]},
            "threat_model": [{"threat_id": "TH-3", "description": "Unclear metadata", "likelihood": "LOW", "impact": "LOW"}],
            "evidence_refs": ["EV-3"],
            "planned_controls": ["No changes; record observation only"],
            "prohibited_side_effects": ["No writes"],
            "verification_plan": ["Verify via read-only metadata"],
            "recovery_plan": ["No mutation performed"],
            "approval_requirement": {"decision": "NOT_REQUIRED_WITH_BASIS", "basis": "Low-risk passive read-only observation", "assessed_by": "MYLUFT", "assessed_at": "2026-01-01T00:00:00Z"}
        }
        validator.validate(case)
        case["approval_requirement"].pop("basis")
        with self.assertRaises(ValidationError):
            validator.validate(case)

    def test_gate_pass_rejects_empty_evidence_or_missing_reviewer(self):
        schema = self.load_schema("gate-evaluation.schema.json")
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        good = {
            "evaluation_id": "EVAL-2",
            "subject_id": "SUBJECT-2",
            "gate_id": "AG-01",
            "status": "PASS",
            "owner": "gate-owner",
            "reviewer": "independent-reviewer",
            "evidence": ["Source edition and exact locator verified."],
            "evaluated_at": "2026-01-01T00:00:00Z"
        }
        validator.validate(good)
        empty = json.loads(json.dumps(good))
        empty["evidence"] = []
        with self.assertRaises(ValidationError):
            validator.validate(empty)
        missing = dict(good)
        missing.pop("reviewer")
        with self.assertRaises(ValidationError):
            validator.validate(missing)

    def test_conditional_gate_requires_authorized_disposition(self):
        schema = self.load_schema("gate-evaluation.schema.json")
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        record = {
            "evaluation_id": "EVAL-3",
            "subject_id": "SUBJECT-3",
            "gate_id": "AG-08",
            "status": "CONDITIONAL",
            "owner": "gate-owner",
            "reviewer": "independent-reviewer",
            "evidence": ["A limited non-critical gap was observed."],
            "disposition": "Deploy only after mitigation M-1 is applied.",
            "disposition_authority": {"approver": "authorized-owner", "decision": "APPROVED", "rationale": "Temporary acceptance within approved limits", "approved_at": "2026-01-01T00:00:00Z"},
            "evaluated_at": "2026-01-01T00:00:00Z"
        }
        validator.validate(record)
        record.pop("disposition_authority")
        with self.assertRaises(ValidationError):
            validator.validate(record)

    def test_fail_blocked_and_not_applicable_gate_results_need_explanation(self):
        schema = self.load_schema("gate-evaluation.schema.json")
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        base = {"evaluation_id":"EVAL-4","subject_id":"SUBJECT-4","gate_id":"AG-03","owner":"gate-owner","evaluated_at":"2026-01-01T00:00:00Z"}
        fail = {**base,"status":"FAIL","reviewer":"independent-reviewer","evidence":["Approval not present."],"finding_ids":["F-1"],"disposition":"Block delivery until approval exists."}
        validator.validate(fail)
        blocked = {**base,"status":"BLOCKED","block_reason":"Required host permission is not available."}
        validator.validate(blocked)
        blocked["block_reason"] = ""
        with self.assertRaises(ValidationError):
            validator.validate(blocked)
        not_applicable = {**base,"status":"NOT_APPLICABLE","reviewer":"independent-reviewer","not_applicable_reason":"This task does not process personal data."}
        validator.validate(not_applicable)
        not_applicable["not_applicable_reason"] = ""
        with self.assertRaises(ValidationError):
            validator.validate(not_applicable)

    def test_full_batteries_swarm_requires_at_least_ten_actual_primary_runs(self):
        schema = json.loads((SCHEMA_DIR / "task.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        task = {
            "task_id": "TASK-SWARM",
            "subject_id": "SUBJECT-SWARM",
            "subject_brief_id": "BRIEF-SWARM",
            "title": "Full Batteries mission",
            "status": "READY",
            "owner": "human-owner",
            "risk_level": "MEDIUM",
            "execution_mode": "FULL_BATTERIES_SWARM",
            "minimum_primary_actual_runs": 10,
            "acceptance_criteria": ["At least ten real primary AgentRuns are evidenced."]
        }
        validator.validate(task)
        task["minimum_primary_actual_runs"] = 12
        validator.validate(task)
        task["minimum_primary_actual_runs"] = 9
        with self.assertRaises(ValidationError):
            validator.validate(task)

    def test_standard_task_does_not_inherit_ten_run_minimum(self):
        schema = json.loads((SCHEMA_DIR / "task.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        task = {
            "task_id": "TASK-STANDARD",
            "subject_id": "SUBJECT-STANDARD",
            "subject_brief_id": "BRIEF-STANDARD",
            "title": "Bounded standard task",
            "status": "READY",
            "owner": "human-owner",
            "risk_level": "LOW",
            "execution_mode": "STANDARD",
            "minimum_primary_actual_runs": 1,
            "acceptance_criteria": ["A bounded task output is accepted."]
        }
        validator.validate(task)
        task["minimum_primary_actual_runs"] = 9
        validator.validate(task)
        task["minimum_primary_actual_runs"] = 10
        with self.assertRaises(ValidationError):
            validator.validate(task)

    def test_mission_pack_templates_are_not_marked_as_worker_count(self):
        schema = json.loads((SCHEMA_DIR / "mission-pack.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        self.assertIn("full_swarm_minimum_primary_workers", schema["required"])
        self.assertNotIn("minimum_primary_workers", schema["properties"])
        self.assertNotIn("maximum", schema["properties"]["full_swarm_minimum_primary_workers"])
        self.assertGreaterEqual(schema["properties"]["full_swarm_minimum_primary_workers"]["minimum"], 10)
        self.assertIn("reusable role-template catalogue", schema["properties"]["members"]["description"].casefold())
        pack = schema_samples()["mission-pack.schema.json"]
        validator.validate(pack)
        pack["full_swarm_minimum_primary_workers"] = 12
        validator.validate(pack)
        pack["full_swarm_minimum_primary_workers"] = 9
        with self.assertRaises(ValidationError):
            validator.validate(pack)

    def test_evidence_reference_fields_are_record_ids_not_free_text(self):
        fields = (
            ("critic-finding.schema.json", "evidence_refs"),
            ("verification-run.schema.json", "evidence_refs"),
            ("protection-case.schema.json", "evidence_refs"),
            ("gate-evaluation.schema.json", "evidence"),
        )
        for filename, field in fields:
            with self.subTest(filename=filename):
                schema = json.loads((SCHEMA_DIR / filename).read_text(encoding="utf-8"))
                description = schema["properties"][field].get("description", "")
                self.assertIn("EvidenceRecord", description)
        protection = json.loads((SCHEMA_DIR / "protection-case.schema.json").read_text(encoding="utf-8"))
        self.assertIn(
            "EvidenceRecord",
            protection["properties"]["threat_model"]["items"]["properties"]["evidence_refs"]["description"]
        )
        self.assertIn(
            "EvidenceRecord",
            protection["properties"]["verification_result"]["properties"]["evidence_refs"]["description"]
        )

    def test_agent_run_requires_host_spawn_evidence_and_terminal_timestamp(self):
        schema = json.loads((SCHEMA_DIR / "agent-run.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        sample = schema_samples()["agent-run.schema.json"]
        validator.validate(sample)
        no_host_id = json.loads(json.dumps(sample))
        no_host_id["spawn_evidence"].pop("host_run_id")
        with self.assertRaises(ValidationError):
            validator.validate(no_host_id)
        no_end = json.loads(json.dumps(sample))
        no_end.pop("ended_at")
        with self.assertRaises(ValidationError):
            validator.validate(no_end)

    def test_work_order_can_exist_before_spawn_but_active_requires_real_run_reference(self):
        schema = json.loads((SCHEMA_DIR / "agent-work-order.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        ready = schema_samples()["agent-work-order.schema.json"]
        validator.validate(ready)
        active = json.loads(json.dumps(ready))
        active["status"] = "ACTIVE"
        active["actual_agent_run_id"] = None
        with self.assertRaises(ValidationError):
            validator.validate(active)
        active["actual_agent_run_id"] = "RUN-LEDGER-1"
        validator.validate(active)

    def test_delegation_request_is_not_authorization_or_spawn(self):
        schema = json.loads((SCHEMA_DIR / "delegation-request.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        request = schema_samples()["delegation-request.schema.json"]
        validator.validate(request)
        authorized = json.loads(json.dumps(request))
        authorized["status"] = "AUTHORIZED"
        authorized["decision_by"] = "MYLUFT"
        authorized["decision_at"] = "2026-01-01T00:01:00Z"
        authorized["resulting_work_order_id"] = "WO-CHILD-1"
        validator.validate(authorized)
        authorized.pop("resulting_work_order_id")
        with self.assertRaises(ValidationError):
            validator.validate(authorized)
        rejected = json.loads(json.dumps(request))
        rejected.update({"status":"REJECTED","decision_by":"MYLUFT","decision_at":"2026-01-01T00:01:00Z","decision_reason":"No independent scope remains."})
        validator.validate(rejected)

    def test_charter_hierarchy_and_cross_cutting_roadmap_are_explicit(self):
        charter = (REPO_ROOT / "docs/00-EMPIRE-CHARTER.md").read_text(encoding="utf-8")
        roadmap = (REPO_ROOT / "docs/04-ROADMAP.md").read_text(encoding="utf-8")
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        catalog = (REPO_ROOT / "docs/16-CONTRACT-CATALOG.md").read_text(encoding="utf-8")
        project_agent = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("AGENTS-PORTABLE.md", charter)
        self.assertIn("repository-specific guidance", charter)
        self.assertNotIn("The root `AGENTS.md` is THE SUBJECT operating constitution", charter)
        self.assertIn("Owner review status — PENDING", charter)
        self.assertIn("docs/16-CONTRACT-CATALOG.md", readme)
        self.assertIn("docs/16-CONTRACT-CATALOG.md", project_agent)
        self.assertIn("SubjectBrief", catalog)
        self.assertIn("data/lifecycle-registry.json", catalog)
        self.assertIn("semantic version", catalog)
        self.assertLess(
            roadmap.index("## Cross-cutting Stage 6 — Protection & Resilience"),
            roadmap.index("## Stage gates")
        )

    def test_subject_and_task_status_vocabularies_are_separate(self):
        subject_schema = json.loads((SCHEMA_DIR / "subject.schema.json").read_text(encoding="utf-8"))
        task_schema = json.loads((SCHEMA_DIR / "task.schema.json").read_text(encoding="utf-8"))
        brief_schema = json.loads((SCHEMA_DIR / "subject-brief.schema.json").read_text(encoding="utf-8"))
        subject_validator = Draft202012Validator(subject_schema)
        task_validator = Draft202012Validator(task_schema)
        brief_validator = Draft202012Validator(brief_schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        subject = schema_samples()["subject.schema.json"]
        task = schema_samples()["task.schema.json"]
        brief = schema_samples()["subject-brief.schema.json"]
        subject_validator.validate(subject)
        task_validator.validate(task)
        brief_validator.validate(brief)
        self.assertEqual(
            set(subject_schema["properties"]["subject_type"]["enum"]),
            set(brief_schema["properties"]["subject_type"]["enum"])
        )
        brief_asset = dict(brief)
        brief_asset["subject_type"] = "asset"
        brief_validator.validate(brief_asset)
        missing_brief_id = dict(brief)
        missing_brief_id.pop("subject_brief_id")
        with self.assertRaises(ValidationError):
            brief_validator.validate(missing_brief_id)
        task_with_subject_state = dict(task)
        task_with_subject_state["status"] = "INTAKE"
        with self.assertRaises(ValidationError):
            task_validator.validate(task_with_subject_state)
        subject_with_execution_state = dict(subject)
        subject_with_execution_state["status"] = "CLAIMED"
        with self.assertRaises(ValidationError):
            subject_validator.validate(subject_with_execution_state)

    def test_task_requires_subject_and_subject_brief_references_and_risk(self):
        schema = json.loads((SCHEMA_DIR / "task.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        task = schema_samples()["task.schema.json"]
        validator.validate(task)
        for field in ("subject_id", "subject_brief_id", "risk_level"):
            invalid = dict(task)
            invalid.pop(field)
            with self.subTest(field=field), self.assertRaises(ValidationError):
                validator.validate(invalid)
        self.assertEqual(schema["$id"], "urn:the-subject:schema:task:2.1.0")
        self.assertTrue({"subject_id", "subject_brief_id", "risk_level"} <= set(schema["required"]))
        self.assertIn("evidence_record_ids", schema["properties"])

    def test_protection_preflight_is_a_gate_not_a_subject_status(self):
        subject_schema = json.loads((SCHEMA_DIR / "subject.schema.json").read_text(encoding="utf-8"))
        subject_states = set(subject_schema["properties"]["status"]["enum"])
        self.assertNotIn("PROTECTION_PREFLIGHT", subject_states)
        for relative in ("AGENTS-PORTABLE.md", "docs/09-THE-SUBJECT-SYSTEM-BLUEPRINT.md"):
            text = (REPO_ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("gate/activity, not a Subject status", text)
        orchestration = (REPO_ROOT / "docs/02-ORCHESTRATION.md").read_text(encoding="utf-8")
        self.assertIn("not a Subject lifecycle status", orchestration)

    def test_subject_brief_lifecycle_requires_explicit_human_acceptance(self):
        brief_schema = json.loads((SCHEMA_DIR / "subject-brief.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(brief_schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        brief = schema_samples()["subject-brief.schema.json"]
        validator.validate(brief)
        accepted = dict(brief)
        accepted.update({"status":"ACCEPTED","accepted_by":"human-owner","accepted_at":"2026-01-01T00:00:00Z"})
        validator.validate(accepted)
        without_acceptance = dict(brief)
        without_acceptance["status"] = "ACCEPTED"
        with self.assertRaises(ValidationError):
            validator.validate(without_acceptance)
        blocked = dict(brief)
        blocked["status"] = "BLOCKED"
        with self.assertRaises(ValidationError):
            validator.validate(blocked)
        blocked["blocked_reason"] = "Owner input required."
        validator.validate(blocked)
        without_risk = dict(brief)
        without_risk.pop("risk_level")
        with self.assertRaises(ValidationError):
            validator.validate(without_risk)

    def test_knowledge_source_requires_rights_and_review_provenance(self):
        schema = json.loads((SCHEMA_DIR / "knowledge-source.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        source = schema_samples()["knowledge-source.schema.json"]
        validator.validate(source)
        missing_rights = dict(source)
        missing_rights.pop("rights_status")
        with self.assertRaises(ValidationError):
            validator.validate(missing_rights)
        for field in ("version", "created_by", "created_at", "updated_at"):
            missing_metadata = dict(source)
            missing_metadata.pop(field)
            with self.subTest(field=field), self.assertRaises(ValidationError):
                validator.validate(missing_metadata)
        unknown_status_without_reason = dict(source)
        unknown_status_without_reason["status"] = "UNKNOWN"
        unknown_status_without_reason.pop("review_note")
        with self.assertRaises(ValidationError):
            validator.validate(unknown_status_without_reason)
        missing_intended_use = dict(source)
        missing_intended_use.pop("intended_uses")
        with self.assertRaises(ValidationError):
            validator.validate(missing_intended_use)
        empty_intended_use = dict(source)
        empty_intended_use["intended_uses"] = []
        with self.assertRaises(ValidationError):
            validator.validate(empty_intended_use)
        missing_review = dict(source)
        missing_review.pop("reviewed_by")
        with self.assertRaises(ValidationError):
            validator.validate(missing_review)
        missing_retrieval = dict(source)
        missing_retrieval.pop("retrieved_at")
        with self.assertRaises(ValidationError):
            validator.validate(missing_retrieval)
        for prohibited_use in ("summary", "short_quotation", "retain_source_text_locally", "redistribution", "commercial_use"):
            unknown_rights_use = dict(source)
            unknown_rights_use["intended_uses"] = [prohibited_use]
            with self.subTest(prohibited_use=prohibited_use), self.assertRaises(ValidationError):
                validator.validate(unknown_rights_use)
        scripture_source = dict(source)
        scripture_source["source_type"] = "quran"
        with self.assertRaises(ValidationError):
            validator.validate(scripture_source)
        scripture_source.update({"scripture_id":"quran","edition_id":"quran-uthmani","language":"ar"})
        validator.validate(scripture_source)
        scripture_source.pop("edition_id")
        with self.assertRaises(ValidationError):
            validator.validate(scripture_source)
        self.assertEqual(schema["$id"], "urn:the-subject:schema:knowledge-source:4.0.0")
        missing_cc_license = dict(source)
        missing_cc_license.update({"rights_status":"CC_LICENSE","rights_note":"Creative Commons terms"})
        missing_cc_license.pop("license_url", None)
        with self.assertRaises(ValidationError):
            validator.validate(missing_cc_license)
        missing_cc_name = dict(source)
        missing_cc_name.update({"rights_status":"CC_LICENSE","license_url":"https://creativecommons.org/licenses/by/4.0/","rights_note":"Creative Commons terms"})
        with self.assertRaises(ValidationError):
            validator.validate(missing_cc_name)
        valid_cc = dict(source)
        valid_cc.update({
            "rights_status":"CC_LICENSE",
            "license_name":"Creative Commons Attribution 4.0 International",
            "license_url":"https://creativecommons.org/licenses/by/4.0/",
            "rights_note":"Attribution is required."
        })
        validator.validate(valid_cc)
        disputed = dict(source)
        disputed["status"] = "DISPUTED"
        validator.validate(disputed)

    def test_evidence_record_requires_a_source_locator_and_review_evidence(self):
        schema = json.loads((SCHEMA_DIR / "evidence-record.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        evidence = schema_samples()["evidence-record.schema.json"]
        validator.validate(evidence)
        for field in ("source_id", "locator", "reviewed_by", "reviewed_at"):
            invalid = dict(evidence)
            invalid.pop(field)
            with self.subTest(field=field), self.assertRaises(ValidationError):
                validator.validate(invalid)
        self.assertIn("source_id", schema["required"])
        self.assertEqual(schema["$id"], "urn:the-subject:schema:evidence-record:2.0.0")
        unknown = dict(evidence)
        unknown["review_status"] = "UNKNOWN"
        unknown.pop("review_note")
        with self.assertRaises(ValidationError):
            validator.validate(unknown)

    def test_knowledge_record_requires_explicit_provenance_by_kind(self):
        schema = json.loads((SCHEMA_DIR / "knowledge-record.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        record = schema_samples()["knowledge-record.schema.json"]
        validator.validate(record)
        self.assertEqual(schema["$id"], "urn:the-subject:schema:knowledge-record:2.0.0")
        source_based = dict(record)
        source_based.pop("source_record_ids")
        with self.assertRaises(ValidationError):
            validator.validate(source_based)
        derived = dict(record)
        derived["provenance_kind"] = "derived_analysis"
        derived.pop("evidence_record_ids")
        with self.assertRaises(ValidationError):
            validator.validate(derived)
        user_supplied = dict(record)
        user_supplied["provenance_kind"] = "user_supplied"
        user_supplied["origin_note"] = "Supplied directly by the human owner."
        validator.validate(user_supplied)
        user_supplied.pop("origin_note")
        with self.assertRaises(ValidationError):
            validator.validate(user_supplied)
        unreviewed_verified = dict(record)
        unreviewed_verified.pop("reviewed_by")
        with self.assertRaises(ValidationError):
            validator.validate(unreviewed_verified)
        unknown = dict(record)
        unknown["review_status"] = "UNKNOWN"
        unknown.pop("review_note")
        with self.assertRaises(ValidationError):
            validator.validate(unknown)

    def test_task_rejects_unstructured_embedded_evidence_objects(self):
        schema = json.loads((SCHEMA_DIR / "task.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        task = schema_samples()["task.schema.json"]
        validator.validate(task)
        embedded = dict(task)
        embedded["findings"] = [{"arbitrary": "untyped"}]
        with self.assertRaises(ValidationError):
            validator.validate(embedded)

    def test_lifecycle_registry_statuses_and_transitions_match_schema_contracts(self):
        registry = json.loads((REPO_ROOT / "data/lifecycle-registry.json").read_text(encoding="utf-8"))
        self.assertEqual(
            {machine["aggregate"] for machine in registry["state_machines"]},
            {"Subject","SubjectBrief","Task","WorkOrder","AgentRun","DelegationRequest","KnowledgeSource","EvidenceRecord","KnowledgeRecord","ProtectionCase","GateEvaluation"}
        )
        task_machine = next(machine for machine in registry["state_machines"] if machine["aggregate"] == "Task")
        claim_guard = task_machine["guards"]["READY->CLAIMED"].casefold()
        self.assertIn("subject_id", claim_guard)
        self.assertIn("subject_brief_id", claim_guard)
        self.assertIn("accepted", claim_guard)
        self.assertIn("same subject", claim_guard)
        brief_machine = next(machine for machine in registry["state_machines"] if machine["aggregate"] == "SubjectBrief")
        acceptance_guard = brief_machine["guards"]["READY->ACCEPTED"].casefold()
        self.assertIn("decision_authority", acceptance_guard)
        self.assertIn("same subject", acceptance_guard)
        for aggregate in ("KnowledgeSource", "EvidenceRecord", "KnowledgeRecord"):
            review_machine = next(machine for machine in registry["state_machines"] if machine["aggregate"] == aggregate)
            self.assertEqual(review_machine["status_property"], "status" if aggregate == "KnowledgeSource" else "review_status")
            self.assertEqual(review_machine["terminal_states"], ["VERIFIED"])
            self.assertEqual(review_machine["transitions"]["VERIFIED"], [])
            self.assertEqual(set(review_machine["transitions"]["NEEDS_REVIEW"]), {"VERIFIED","DISPUTED","UNKNOWN"})
            self.assertIn("NEEDS_REVIEW->VERIFIED", review_machine["guards"])
            self.assertIn("NEEDS_REVIEW->DISPUTED", review_machine["guards"])
            self.assertIn("UNKNOWN->NEEDS_REVIEW", review_machine["guards"])
            self.assertIn("immutable", review_machine["guards"]["record_policy"].casefold())
        for machine in registry["state_machines"]:
            with self.subTest(aggregate=machine["aggregate"]):
                schema = json.loads((REPO_ROOT / machine["schema_path"]).read_text(encoding="utf-8"))
                declared = set(schema["properties"][machine["status_property"]]["enum"])
                self.assertEqual(set(machine["states"]), declared)
                self.assertEqual(set(machine["transitions"]), declared)
                for state, targets in machine["transitions"].items():
                    self.assertTrue(set(targets) <= declared, f"Unknown target state from {state}")
                for terminal in machine["terminal_states"]:
                    self.assertEqual(machine["transitions"][terminal], [])

    def test_verification_and_delivery_records_require_exact_commit_and_observed_result(self):
        verify_schema = json.loads((SCHEMA_DIR / "verification-run.schema.json").read_text(encoding="utf-8"))
        deliver_schema = json.loads((SCHEMA_DIR / "delivery-record.schema.json").read_text(encoding="utf-8"))
        verify = Draft202012Validator(verify_schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        deliver = Draft202012Validator(deliver_schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
        verify_sample = schema_samples()["verification-run.schema.json"]
        delivery_sample = schema_samples()["delivery-record.schema.json"]
        verify.validate(verify_sample)
        deliver.validate(delivery_sample)
        broken_verify = dict(verify_sample)
        broken_verify["commit_sha"] = "not-a-sha"
        with self.assertRaises(ValidationError):
            verify.validate(broken_verify)
        broken_delivery = dict(delivery_sample)
        broken_delivery.pop("ci_workflow_url")
        with self.assertRaises(ValidationError):
            deliver.validate(broken_delivery)

    def test_empty_registry_object_fails_closed(self):
        def mutate(root):
            (root / "data/asmaul-husna-role-registry.json").write_text("{}", encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("missing required top-level keys", result.stdout)

    def test_wrong_registry_root_type_fails_closed(self):
        for payload in ("[]", "null", '"not-an-object"'):
            with self.subTest(payload=payload):
                def mutate(root, value=payload):
                    (root / "data/asmaul-husna-role-registry.json").write_text(value, encoding="utf-8")
                result = self.run_in_sandbox(mutate)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("expected a JSON object", result.stdout)

    def test_missing_required_registry_key_fails_closed(self):
        def mutate(root):
            path = root / "data/asmaul-husna-role-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload.pop("teams")
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("missing required top-level keys", result.stdout)

    def test_pack_role_id_must_match_canonical_role(self):
        def mutate(root):
            path = root / "data/mission-pack-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["packs"][0]["members"][0]["role_id"] = "NOT_THE_CANONICAL_ROLE"
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("canonical value", result.stdout)

    def test_pack_gate_must_exist_in_gate_registry(self):
        def mutate(root):
            path = root / "data/mission-pack-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["packs"][0]["gates"][0] = "AG-99"
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("unknown/invalid gate ID", result.stdout)

    def test_team_must_have_exactly_nine_roles_even_when_team_id_is_valid(self):
        def mutate(root):
            path = root / "data/asmaul-husna-role-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["roles"][0]["team_id"] = "T02"
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("must have exactly 9 assigned roles", result.stdout)

    def test_pack_functional_title_must_match_canonical_role(self):
        def mutate(root):
            path = root / "data/mission-pack-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["packs"][0]["members"][0]["functional_title"] = "Altered Title"
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("functional_title", result.stdout)

    def test_pack_team_id_must_match_canonical_role(self):
        def mutate(root):
            path = root / "data/mission-pack-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["packs"][0]["members"][0]["team_id"] = "T02"
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("team_id", result.stdout)

    def test_pack_cannot_duplicate_a_role_template(self):
        def mutate(root):
            path = root / "data/mission-pack-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["packs"][0]["members"][1] = dict(payload["packs"][0]["members"][0])
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("must not be duplicated", result.stdout)

    def test_provider_scripture_reference_must_exist(self):
        def mutate(root):
            path = root / "data/scripture-tools-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["providers"][0]["scripture_ids"].append("not-a-scripture")
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("unknown/invalid scripture_id", result.stdout)

    def test_invalid_draft_schema_is_rejected_by_repository_validator(self):
        def mutate(root):
            path = root / "schemas/intentional-invalid.schema.json"
            path.write_text(
                json.dumps({
                    "$schema": "https://json-schema.org/draft/2020-12/schema",
                    "$id": "urn:test:invalid-schema",
                    "type": "not-a-json-schema-type",
                }),
                encoding="utf-8",
            )
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("invalid Draft 2020-12 schema", result.stdout)

    def test_role_must_reference_existing_team_and_team_has_nine_roles(self):
        def mutate(root):
            path = root / "data/asmaul-husna-role-registry.json"
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload["roles"][0]["team_id"] = "T99"
            path.write_text(json.dumps(payload), encoding="utf-8")
        result = self.run_in_sandbox(mutate)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("unknown/invalid team_id", result.stdout)


if __name__ == "__main__":
    unittest.main()
