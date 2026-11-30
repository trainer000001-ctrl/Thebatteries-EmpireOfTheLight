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
        "agent-work-order.schema.json": {
            "task_id": "TASK-1",
            "agent_id": "worker-1",
            "objective": "Complete a bounded validation task.",
            "scope": {"include": ["scripts/"], "exclude": ["secrets/"]},
            "acceptance_criteria": ["All checks pass."],
            "evidence_required": ["Test output."],
        },
        "task.schema.json": {
            "task_id": "TASK-1",
            "title": "Validate source references",
            "status": "INTAKE",
            "owner": "myluft",
            "acceptance_criteria": ["All references resolve."],
        },
        "knowledge-source.schema.json": {
            "source_id": "SRC-1",
            "source_type": "repository",
            "title": "Example repository",
            "locator": "README.md",
            "status": "VERIFIED",
        },
        "subject-brief.schema.json": {
            "subject_id": "SUBJECT-1",
            "title": "Example subject",
            "intent": "Verify contract integrity.",
            "desired_outcome": "A reproducible validation result.",
            "owner": "human-owner",
            "scope": {"include": ["schemas/"], "exclude": ["runtime/"]},
            "acceptance_criteria": ["The schema checks pass."],
        },
        "mission-pack.schema.json": {
            "pack_id": "SAMPLE",
            "version": "1.0.0",
            "title": "Sample Pack",
            "mission_profile": "Schema fixture only.",
            "coordinator": "MYLUFT",
            "minimum_primary_workers": 10,
            "members": members,
        },
        "gate-evaluation.schema.json": {
            "evaluation_id": "EVAL-1",
            "subject_id": "SUBJECT-1",
            "gate_id": "AG-01",
            "status": "PASS",
            "owner": "gate-owner",
            "evidence": ["Verified source record."],
            "evaluated_at": "2026-01-01T00:00:00Z",
        },
        "protection-case.schema.json": {
            "case_id": "CASE-1",
            "subject_id": "SUBJECT-1",
            "title": "Example protection case",
            "owner_or_steward": "asset-owner",
            "protected_interests": ["information integrity"],
            "authority_basis": "Owner-provided authorization reference.",
            "scope": {"include": ["owned-repository/"], "exclude": ["third-party-systems/"]},
            "threat_model": [],
            "evidence_refs": [],
            "planned_controls": [],
            "prohibited_side_effects": ["No third-party access."],
            "verification_plan": ["Review the test output."],
            "recovery_plan": ["Restore the known-good commit."],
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
