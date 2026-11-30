#!/usr/bin/env python3
"""Validate THE SUBJECT blueprint, registries, schemas, and local Markdown links."""
from pathlib import Path
import json
import re
import sys
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
CHECKS = 0

def check(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        ERRORS.append(message)

def load_json(rel, required_keys=(), required_types=None, record_arrays=()):
    """Load a registry as a non-empty, correctly-shaped JSON object.

    Invalid or incomplete documents return None and always add a validation
    error. Callers may safely skip downstream checks only after this explicit
    failure has been recorded.
    """
    try:
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception as exc:
        ERRORS.append(f"{rel}: invalid JSON: {exc}")
        return None

    if not isinstance(data, dict):
        ERRORS.append(f"{rel}: expected a JSON object at the document root, got {type(data).__name__}")
        return None

    missing = sorted(set(required_keys) - set(data))
    if missing:
        ERRORS.append(f"{rel}: missing required top-level keys: {', '.join(missing)}")
        return None

    for key, expected_type in (required_types or {}).items():
        if not isinstance(data.get(key), expected_type):
            expected_name = getattr(expected_type, "__name__", str(expected_type))
            actual_name = type(data.get(key)).__name__
            ERRORS.append(f"{rel}: '{key}' must be {expected_name}, got {actual_name}")
            return None

    for key in record_arrays:
        records = data.get(key)
        if not isinstance(records, list) or any(not isinstance(record, dict) for record in records):
            ERRORS.append(f"{rel}: '{key}' must be an array of JSON objects")
            return None

    return data


def validate_schema_documents():
    """Validate every repository schema against JSON Schema Draft 2020-12."""
    schema_paths = sorted((ROOT / "schemas").glob("*.schema.json"))
    check(bool(schema_paths), "At least one *.schema.json file must exist")

    seen_ids = set()
    for path in schema_paths:
        rel = path.relative_to(ROOT).as_posix()
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(document, dict):
                raise TypeError("schema root must be a JSON object")
            expected_draft = "https://json-schema.org/draft/2020-12/schema"
            if document.get("$schema") != expected_draft:
                check(False, f"{rel}: schema must declare Draft 2020-12")
                continue
            Draft202012Validator.check_schema(document)
            check(True, f"{rel}: valid JSON Schema Draft 2020-12")
            schema_id = document.get("$id")
            if schema_id:
                check(schema_id not in seen_ids, f"{rel}: duplicate schema $id: {schema_id}")
                seen_ids.add(schema_id)
        except Exception as exc:
            check(False, f"{rel}: invalid Draft 2020-12 schema: {exc}")


def validate_cross_registry_integrity(roles_doc, packs_doc, gates_doc, scriptures, tools_doc):
    """Enforce stable references across canonical registries and Pack templates."""
    if not all(isinstance(doc, dict) for doc in (roles_doc, packs_doc, gates_doc, scriptures, tools_doc)):
        return

    roles = roles_doc.get("roles", [])
    teams = roles_doc.get("teams", [])
    packs = packs_doc.get("packs", [])
    gates = gates_doc.get("gates", [])
    sources = scriptures.get("sources", [])
    providers = tools_doc.get("providers", [])
    proposed_tools = tools_doc.get("proposed_tools", [])

    # The role catalogue is the canonical source for role and team identity.
    team_ids = [team.get("team_id") for team in teams]
    team_names = [team.get("name") for team in teams]
    valid_team_ids = [value for value in team_ids if isinstance(value, str) and value]
    valid_team_names = [value for value in team_names if isinstance(value, str) and value]
    check(len(valid_team_ids) == len(team_ids), "Role registry: every team must have a non-empty string team_id")
    check(len(valid_team_names) == len(team_names), "Role registry: every team must have a non-empty string name")
    check(len(valid_team_ids) == len(set(valid_team_ids)), "Role registry: team IDs must be unique")
    check(len(valid_team_names) == len(set(valid_team_names)), "Role registry: team names must be unique")

    known_team_ids = set(valid_team_ids)
    role_by_number = {}
    assigned_counts = {team_id: 0 for team_id in known_team_ids}

    for index, role in enumerate(roles):
        role_number = role.get("number")
        role_id = role.get("functional_role_id")
        team_id = role.get("team_id")
        number_is_valid = isinstance(role_number, int) and not isinstance(role_number, bool)
        role_id_is_valid = isinstance(role_id, str) and bool(role_id)
        team_id_is_valid = isinstance(team_id, str) and team_id in known_team_ids
        check(number_is_valid, f"Role registry: role at index {index} must have an integer number")
        check(role_id_is_valid, f"Role registry: role at index {index} must have a non-empty functional_role_id")
        check(team_id_is_valid, f"Role registry: role #{role_number} references unknown/invalid team_id {team_id!r}")

        if number_is_valid:
            check(role_number not in role_by_number, f"Role registry: duplicate role number {role_number}")
            role_by_number.setdefault(role_number, role)
        if team_id_is_valid:
            assigned_counts[team_id] += 1

    for team in teams:
        team_id = team.get("team_id")
        if isinstance(team_id, str) and team_id in assigned_counts:
            actual_count = assigned_counts[team_id]
            check(actual_count == 9,
                  f"Role registry: team {team_id} must have exactly 9 assigned roles; found {actual_count}")
            check(team.get("role_count") == actual_count,
                  f"Role registry: team {team_id} declares role_count={team.get('role_count')!r}, actual={actual_count}")

    # Every Pack member must resolve to exactly one canonical role record.
    pack_ids = [pack.get("pack_id") for pack in packs]
    valid_pack_ids = [value for value in pack_ids if isinstance(value, str) and value]
    check(len(valid_pack_ids) == len(pack_ids), "Mission Pack registry: every Pack must have a non-empty string pack_id")
    check(len(valid_pack_ids) == len(set(valid_pack_ids)), "Mission Pack registry: pack IDs must be unique")

    for pack in packs:
        pack_id = pack.get("pack_id", "<unknown>")
        members = pack.get("members", [])
        if not isinstance(members, list) or any(not isinstance(member, dict) for member in members):
            check(False, f"Mission Pack {pack_id}: members must be an array of objects")
            continue

        member_numbers = [member.get("role_number") for member in members]
        member_ids = [member.get("role_id") for member in members]
        valid_numbers = [value for value in member_numbers if isinstance(value, int) and not isinstance(value, bool)]
        valid_ids = [value for value in member_ids if isinstance(value, str) and value]
        check(len(valid_numbers) == len(member_numbers), f"Mission Pack {pack_id}: every role_number must be an integer")
        check(len(valid_ids) == len(member_ids), f"Mission Pack {pack_id}: every role_id must be a non-empty string")
        check(len(valid_numbers) == len(set(valid_numbers)),
              f"Mission Pack {pack_id}: role_number values must not be duplicated")
        check(len(valid_ids) == len(set(valid_ids)),
              f"Mission Pack {pack_id}: role_id values must not be duplicated")

        for member in members:
            role_number = member.get("role_number")
            canonical = role_by_number.get(role_number) if isinstance(role_number, int) and not isinstance(role_number, bool) else None
            if canonical is None:
                check(False, f"Mission Pack {pack_id}: unknown/invalid role_number {role_number!r}")
                continue
            for field, canonical_field in (
                ("role_id", "functional_role_id"),
                ("functional_title", "functional_title"),
                ("team_id", "team_id"),
            ):
                expected = canonical.get(canonical_field)
                actual = member.get(field)
                check(actual == expected,
                      f"Mission Pack {pack_id}: role #{role_number} {field}={actual!r}; canonical value is {expected!r}")

        pack_gates = pack.get("gates", [])
        if not isinstance(pack_gates, list):
            check(False, f"Mission Pack {pack_id}: gates must be an array")
            continue

    # Pack gate references must resolve to the canonical Angelic Gate registry.
    gate_ids = [gate.get("gate_id") for gate in gates]
    valid_gate_ids = [value for value in gate_ids if isinstance(value, str) and value]
    check(len(valid_gate_ids) == len(gate_ids), "Angelic Gate registry: every gate must have a non-empty string gate_id")
    check(len(valid_gate_ids) == len(set(valid_gate_ids)), "Angelic Gate registry: gate IDs must be unique")
    known_gate_ids = set(valid_gate_ids)
    # Pack gates are checked after the canonical set is assembled.
    for pack in packs:
        pack_gates = pack.get("gates", [])
        if isinstance(pack_gates, list):
            for gate_id in pack_gates:
                check(isinstance(gate_id, str) and gate_id in known_gate_ids,
                      f"Mission Pack {pack.get('pack_id', '<unknown>')}: unknown/invalid gate ID {gate_id!r}")

    # Provider scripture references must resolve to registered scripture IDs.
    scripture_ids = {
        source.get("id") for source in sources
        if isinstance(source.get("id"), str) and source.get("id")
    }
    source_ids = [source.get("id") for source in sources]
    valid_source_ids = [value for value in source_ids if isinstance(value, str) and value]
    check(len(valid_source_ids) == len(source_ids), "Scripture registry: every source must have a non-empty string id")
    check(len(valid_source_ids) == len(set(valid_source_ids)), "Scripture registry: source IDs must be unique")

    provider_ids = [provider.get("provider_id") for provider in providers]
    valid_provider_ids = [value for value in provider_ids if isinstance(value, str) and value]
    tool_ids = [tool.get("tool_id") for tool in proposed_tools]
    valid_tool_ids = [value for value in tool_ids if isinstance(value, str) and value]
    check(len(valid_provider_ids) == len(provider_ids), "Scripture tools registry: every provider must have a non-empty string provider_id")
    check(len(valid_tool_ids) == len(tool_ids), "Scripture tools registry: every proposed tool must have a non-empty string tool_id")
    check(len(valid_provider_ids) == len(set(valid_provider_ids)), "Scripture tools registry: provider IDs must be unique")
    check(len(valid_tool_ids) == len(set(valid_tool_ids)), "Scripture tools registry: proposed tool IDs must be unique")

    for provider in providers:
        provider_id = provider.get("provider_id", "<unknown>")
        referenced_ids = provider.get("scripture_ids", [])
        check(isinstance(referenced_ids, list),
              f"Scripture provider {provider_id}: scripture_ids must be an array")
        if isinstance(referenced_ids, list):
            for scripture_id in referenced_ids:
                check(isinstance(scripture_id, str) and scripture_id in scripture_ids,
                      f"Scripture provider {provider_id}: unknown/invalid scripture_id {scripture_id!r}")


def validate_asmaul_husna_reference_metadata(roles_doc):
    """Validate provenance metadata for duplicate Asmaul Husna display forms."""
    if not isinstance(roles_doc, dict):
        return
    policy = roles_doc.get("reference_metadata_policy", {})
    check(policy.get("status") == "owner_source_selection_required_for_duplicate_display_forms",
          "Asmaul Husna reference policy must keep duplicate display forms under owner source selection")
    check(policy.get("owner_numbering_policy", "").startswith("Never renumber or alter"),
          "Asmaul Husna reference policy must preserve owner numbering and role identity")

    metadata_schema = load_json(
        "schemas/asmaul-husna-reference.schema.json",
        required_keys=("$schema", "$id", "type", "properties", "required"),
        required_types={"$schema": str, "$id": str, "type": str, "properties": dict, "required": list},
    )
    if not metadata_schema:
        return
    metadata_validator = Draft202012Validator(
        metadata_schema,
        format_checker=Draft202012Validator.FORMAT_CHECKER,
    )

    roles = roles_doc.get("roles", [])
    by_display = {}
    for role in roles:
        display = role.get("transliteration")
        if isinstance(display, str):
            by_display.setdefault(display.casefold(), []).append(role)

    duplicate_groups = [group for group in by_display.values() if len(group) > 1]
    check(bool(duplicate_groups), "Asmaul Husna registry must detect duplicate display transliterations")
    for group in duplicate_groups:
        display = group[0].get("transliteration")
        for role in group:
            number = role.get("number")
            metadata = role.get("reference_metadata")
            check(isinstance(metadata, dict),
                  f"Asmaul Husna role #{number} ({display}) must include reference_metadata for its duplicate display form")
            if not isinstance(metadata, dict):
                continue
            try:
                metadata_validator.validate(metadata)
                check(True, f"Asmaul Husna role #{number}: reference metadata schema valid")
            except Exception as exc:
                check(False, f"Asmaul Husna role #{number}: invalid reference metadata: {exc}")
                continue
            check(metadata.get("original_display_transliteration") == display,
                  f"Asmaul Husna role #{number}: metadata must preserve the current display transliteration")
            check(metadata.get("review_status") == "OWNER_SOURCE_SELECTION_REQUIRED",
                  f"Asmaul Husna role #{number}: unresolved duplicate must await owner source selection")
            check(metadata.get("selected_arabic_orthography") is None
                  and metadata.get("selected_transliteration") is None
                  and metadata.get("source_list_id") is None,
                  f"Asmaul Husna role #{number}: selected form/list must remain unset pending owner decision")



def validate_lifecycle_contracts(lifecycle_doc):
    """Check lifecycle status vocabularies and transition edges against schemas."""
    if not isinstance(lifecycle_doc, dict):
        return

    machines = lifecycle_doc.get("state_machines", [])
    aggregate_names = [machine.get("aggregate") for machine in machines]
    required_aggregates = {
        "Subject", "Task", "WorkOrder", "AgentRun",
        "DelegationRequest", "ProtectionCase", "GateEvaluation"
    }
    check(set(aggregate_names) == required_aggregates and len(aggregate_names) == len(set(aggregate_names)),
          "Lifecycle registry must define each core aggregate exactly once")

    for machine in machines:
        aggregate = machine.get("aggregate", "<unknown>")
        schema_path = machine.get("schema_path")
        status_property = machine.get("status_property", "status")
        states = machine.get("states", [])
        terminal_states = machine.get("terminal_states", [])
        transitions = machine.get("transitions", {})
        check(isinstance(schema_path, str) and schema_path.endswith(".schema.json"),
              f"Lifecycle {aggregate}: schema_path must reference a JSON schema")
        check(isinstance(states, list) and bool(states) and len(states) == len(set(states)),
              f"Lifecycle {aggregate}: states must be a non-empty unique list")
        check(isinstance(transitions, dict) and set(transitions) == set(states),
              f"Lifecycle {aggregate}: every state must have exactly one transitions entry")
        check(set(terminal_states) <= set(states),
              f"Lifecycle {aggregate}: terminal_states contains an unknown state")

        if not isinstance(schema_path, str):
            continue
        schema = load_json(schema_path, required_keys=("$schema", "$id", "properties"),
                           required_types={"$schema": str, "$id": str, "properties": dict})
        if not schema:
            continue
        status_enum = schema.get("properties", {}).get(status_property, {}).get("enum")
        check(isinstance(status_enum, list) and set(status_enum) == set(states),
              f"Lifecycle {aggregate}: registry states must exactly match {schema_path} properties.{status_property}.enum")

        if not isinstance(transitions, dict):
            continue
        for state, targets in transitions.items():
            if not isinstance(targets, list):
                check(False, f"Lifecycle {aggregate}: transitions for {state} must be an array")
                continue
            check(set(targets) <= set(states),
                  f"Lifecycle {aggregate}: transition from {state} targets an unknown state")
            if state in terminal_states:
                check(len(targets) == 0,
                      f"Lifecycle {aggregate}: terminal state {state} cannot have outgoing transitions")
            check(state not in targets,
                  f"Lifecycle {aggregate}: self-transition for {state} must be explicit in a future decision, not implicit")

        guards = machine.get("guards", {})
        check(isinstance(guards, dict) and bool(guards),
              f"Lifecycle {aggregate}: transition guards or immutable-record policy must be documented")


REQUIRED = [
    "AGENTS.md", "AGENTS-PORTABLE.md", "README.md",
    "docs/00-EMPIRE-CHARTER.md", "docs/01-PRODUCT-BLUEPRINT.md",
    "docs/02-ORCHESTRATION.md", "docs/03-KNOWLEDGE-GOVERNANCE.md",
    "docs/04-ROADMAP.md", "docs/05-SYSTEM-ARCHITECTURE.md",
    "docs/06-DOMAIN-MODEL.md", "docs/07-LOCAL-DEVELOPMENT.md",
    "docs/08-DECISIONS.md",
    "docs/09-THE-SUBJECT-SYSTEM-BLUEPRINT.md",
    "docs/10-THE-BATTERIES-PACKS-AND-DELEGATION.md",
    "docs/11-FOUR-SCRIPTURE-KNOWLEDGE-TOOLS.md",
    "docs/12-ANGELIC-GATE-ASSURANCE.md",
    "data/asmaul-husna-role-registry.json", "data/prophetic-legacy.json",
    "data/angelic-reference.json", "data/scripture-register.json",
    "data/mission-pack-registry.json", "data/angelic-gate-registry.json",
    "data/scripture-tools-registry.json",
    "schemas/agent-work-order.schema.json", "schemas/agent-run.schema.json", "schemas/delegation-request.schema.json", "schemas/task.schema.json",
    "schemas/knowledge-source.schema.json", "schemas/subject-brief.schema.json",
    "schemas/mission-pack.schema.json", "schemas/gate-evaluation.schema.json", "schemas/protection-case.schema.json",
    "data/protection-principles.json",
    "docs/13-PROTECTION-DOCTRINE.md",
    "data/lifecycle-registry.json",
    "schemas/subject.schema.json", "schemas/critic-finding.schema.json",
    "schemas/asmaul-husna-reference.schema.json",
    "schemas/verification-run.schema.json", "schemas/delivery-record.schema.json",
]

for rel in REQUIRED:
    check((ROOT / rel).is_file(), f"Missing required file: {rel}")

for rel in REQUIRED:
    path = ROOT / rel
    if path.suffix != ".json" or not path.exists():
        continue
    try:
        json.loads(path.read_text(encoding="utf-8"))
        check(True, f"{rel} parses")
    except Exception as exc:
        check(False, f"{rel} invalid JSON: {exc}")

roles_doc = load_json("data/asmaul-husna-role-registry.json", required_keys=("roles", "teams", "runtime_policy", "reference_metadata_policy"), required_types={"roles": list, "teams": list, "runtime_policy": dict, "reference_metadata_policy": dict}, record_arrays=("roles", "teams"))
prophets = load_json("data/prophetic-legacy.json", required_keys=("records", "codename_policy"), required_types={"records": list, "codename_policy": dict}, record_arrays=("records",))
angels = load_json("data/angelic-reference.json", required_keys=("records", "codename_policy"), required_types={"records": list, "codename_policy": dict}, record_arrays=("records",))
scriptures = load_json("data/scripture-register.json", required_keys=("sources", "priority_policy"), required_types={"sources": list, "priority_policy": dict}, record_arrays=("sources",))
packs_doc = load_json("data/mission-pack-registry.json", required_keys=("packs", "policy", "protection_policy"), required_types={"packs": list, "policy": dict, "protection_policy": dict}, record_arrays=("packs",))
protection_doc = load_json("data/protection-principles.json", required_keys=("doctrine", "protected_interests", "operating_principles", "mission_cycle", "prohibited_interpretations", "required_case_fields", "status_values", "status_requirements", "approval_policy", "review_policy"), required_types={"protected_interests": list, "operating_principles": list, "mission_cycle": list, "prohibited_interpretations": list, "required_case_fields": list, "status_values": list, "status_requirements": dict, "approval_policy": dict, "review_policy": dict})
protection_schema = load_json("schemas/protection-case.schema.json", required_keys=("$schema", "$id", "type", "properties", "required"), required_types={"$schema": str, "$id": str, "type": str, "properties": dict, "required": list})
gates_doc = load_json("data/angelic-gate-registry.json", required_keys=("status", "evaluation_states", "rules", "gates"), required_types={"status": str, "evaluation_states": list, "rules": dict, "gates": list}, record_arrays=("gates",))
tools_doc = load_json("data/scripture-tools-registry.json", required_keys=("policy", "providers", "proposed_tools"), required_types={"policy": dict, "providers": list, "proposed_tools": list}, record_arrays=("providers", "proposed_tools"))
lifecycle_doc = load_json("data/lifecycle-registry.json", required_keys=("schema_version", "state_machines"), required_types={"schema_version": str, "state_machines": list}, record_arrays=("state_machines",))

validate_schema_documents()
validate_cross_registry_integrity(roles_doc, packs_doc, gates_doc, scriptures, tools_doc)
validate_asmaul_husna_reference_metadata(roles_doc)
validate_lifecycle_contracts(lifecycle_doc)

portable_path = ROOT / "AGENTS-PORTABLE.md"
portable_agent = portable_path.read_text(encoding="utf-8") if portable_path.is_file() else ""
project_agent = (ROOT / "AGENTS.md").read_text(encoding="utf-8") if (ROOT / "AGENTS.md").is_file() else ""

if portable_agent:
    portable_headings = [
        "## 0. PORTABLE CONTRACT",
        "## 1. THE SUBJECT",
        "## 2. MISSION",
        "## 3. RIOT WORK DNA",
        "## 4. THE BATTERIES",
        "## 5. MISSION PACKS",
        "## 6. AGENT ORCHESTRATION",
        "## 7. KNOWLEDGE ARCHIVES",
        "## 8. FOUR-SCRIPTURE",
        "## 9. ANGELIC GATE",
        "## 10. SYSTEM MODEL",
        "## 11. CONTEXT",
        "## 12. WORK ORDERS",
        "## 13. DEFINITION OF DONE",
        "## 14. CONTINUITY",
    ]
    check(all(h in portable_agent for h in portable_headings), "Portable constitution is missing one or more required operating sections")
    check("SEEK & DESTROY" in portable_agent and "PROTECTING WHAT SHOULD BE PROTECTED" in portable_agent, "Portable mission doctrine is incomplete")
    check("protection preflight" in portable_agent.casefold(), "Portable protection preflight is missing")

    internal_paths = re.findall(r"(?<![\\w.-])(?:docs|data|schemas|scripts)/[A-Za-z0-9_./-]+", portable_agent)
    check(not internal_paths, f"Portable constitution must not depend on repository paths: {internal_paths[:5]}")
    check("Thebatteries-EmpireOfTheLight" not in portable_agent, "Portable constitution must not identify or depend on its source repository")
    check("no particular repository, directory, script, schema" in portable_agent, "Portable contract must explicitly state its environment independence")

    if roles_doc:
        missing_roles = [
            f"#{int(role.get('number', 0)):02d} {role.get('transliteration', '')} — {role.get('functional_title', '')}"
            for role in roles_doc.get("roles", [])
            if f"#{int(role.get('number', 0)):02d} {role.get('transliteration', '')} — {role.get('functional_title', '')}" not in portable_agent
        ]
        check(len(roles_doc.get("roles", [])) == 99 and not missing_roles, f"Portable role index must match all 99 registry roles; missing: {missing_roles[:5]}")
        missing_teams = [
            f"### {team.get('team_id')} — {team.get('name')}"
            for team in roles_doc.get("teams", [])
            if f"### {team.get('team_id')} — {team.get('name')}" not in portable_agent
        ]
        check(len(roles_doc.get("teams", [])) == 11 and not missing_teams, f"Portable role index must match all 11 teams; missing: {missing_teams}")

    if prophets:
        missing_prophets = [
            f"{int(record.get('order', 0)):02d} {record.get('name', '')} — {record.get('archive_callsign', '')}"
            for record in prophets.get("records", [])
            if f"{int(record.get('order', 0)):02d} {record.get('name', '')} — {record.get('archive_callsign', '')}" not in portable_agent
        ]
        check(len(prophets.get("records", [])) == 25 and not missing_prophets, f"Portable Prophetic Legacy index must match 25 records; missing: {missing_prophets[:5]}")

    if angels:
        missing_angels = [
            f"{int(record.get('order', 0)):02d} {record.get('name', '')} — {record.get('archive_callsign', '')}"
            for record in angels.get("records", [])
            if f"{int(record.get('order', 0)):02d} {record.get('name', '')} — {record.get('archive_callsign', '')}" not in portable_agent
        ]
        check(len(angels.get("records", [])) == 10 and not missing_angels, f"Portable Angelic Duty index must match 10 records; missing: {missing_angels}")

    if packs_doc:
        check(all(pack_id in portable_agent for pack_id in ("GREENMAN", "RAHMAH")), "Portable constitution must include GREENMAN and RAHMAH packs")

    if gates_doc:
        missing_gates = [f"AG-{i:02d}" for i in range(1, 11) if f"AG-{i:02d}" not in portable_agent]
        check(not missing_gates, f"Portable constitution must include all ten ANGELIC GATE checkpoints; missing: {missing_gates}")

    protection_cycle = [
        "IDENTIFY", "AUTHORIZE", "SEEK", "EXPOSE", "CONTAIN",
        "DESTROY", "RESTORE & BUILD", "VERIFY", "GUARD", "LEARN"
    ]
    check(all(stage in portable_agent for stage in protection_cycle), "Portable constitution is missing one or more protection-cycle stages")

check(project_agent.startswith("# THE BATTERIES — Repository Agent Instructions"), "Root AGENTS.md must remain explicitly project-specific")
check("AGENTS-PORTABLE.md" in project_agent and "repository-specific" in project_agent, "Project AGENTS.md must explain the portable/project distinction")

charter_path = ROOT / "docs/00-EMPIRE-CHARTER.md"
roadmap_path = ROOT / "docs/04-ROADMAP.md"
charter_text = charter_path.read_text(encoding="utf-8") if charter_path.is_file() else ""
roadmap_text = roadmap_path.read_text(encoding="utf-8") if roadmap_path.is_file() else ""
check("AGENTS-PORTABLE.md" in charter_text and "repository-specific guidance" in charter_text,
      "Empire Charter must distinguish the portable constitution from repository AGENTS.md")
check("root `AGENTS.md` is THE SUBJECT operating constitution" not in charter_text,
      "Empire Charter must not identify repository AGENTS.md as the portable operating constitution")
check("Owner review status — PENDING" in charter_text,
      "Unapproved Charter addendum must retain an explicit pending owner-review status")
stage6_position = roadmap_text.find("## Cross-cutting Stage 6 — Protection & Resilience")
stage_gates_position = roadmap_text.find("## Stage gates")
check(stage6_position >= 0 and stage_gates_position > stage6_position,
      "Roadmap must define Protection & Resilience as a cross-cutting stage before the overall stage gates")

if roles_doc:
    roles = roles_doc.get("roles", [])
    nums = [x.get("number") for x in roles]
    ids = [x.get("functional_role_id") for x in roles]
    teams = roles_doc.get("teams", [])
    check(len(roles) == 99, "Expected 99 specialist role references")
    check(nums == list(range(1, 100)), "Role numbers must cover 1..99 in order")
    check(len(set(ids)) == 99, "Functional role IDs must be unique")
    check(len(teams) == 11 and all(t.get("role_count") == 9 for t in teams), "Expected 11 teams with 9 roles each")
    runtime_policy = roles_doc.get("runtime_policy", {})
    check(runtime_policy.get("default_execution_mode") == "STANDARD", "STANDARD must be the default execution mode")
    check(runtime_policy.get("execution_modes") == ["STANDARD", "FULL_BATTERIES_SWARM"], "Execution mode registry mismatch")
    check(runtime_policy.get("full_batteries_swarm_minimum_primary_runs") == 10, "Full Batteries swarm must target ten actual primary runs")
    check(runtime_policy.get("full_swarm_requires_explicit_selection") is True, "Full Batteries swarm must require explicit selection")
    check(runtime_policy.get("pack_role_templates_are_not_spawn_count") is True, "Pack role templates must not be counted as spawned workers")
    check(all(x.get("inspiration_reference_only") for x in roles), "Asmaul Husna references must remain inspiration-only")
    by_num = {x.get("number"): x.get("transliteration") for x in roles}
    anchors = {67:"Al-Ahad",68:"As-Samad",69:"Al-Qadir",71:"Al-Muqaddim",72:"Al-Mu'akhkhir",73:"Al-Awwal",74:"Al-Akhir"}
    check(all(by_num.get(n) == v for n,v in anchors.items()), "Owner-requested Asmaul Husna numbering anchors changed")

if prophets:
    records = prophets.get("records", [])
    codes = [x.get("archive_callsign") for x in records]
    check(len(records) == 25, "Expected 25 commonly taught prophet references")
    check(records[-1].get("name") == "Muhammad ﷺ", "Muhammad ﷺ must be final in selected list")
    check(all(x.get("not_agent") and x.get("spawnable") is False for x in records), "Prophets must never become agent profiles")
    check(all(codes) and len(set(codes)) == 25, "Prophetic archive callsigns must be present and unique")
    check(prophets.get("codename_policy", {}).get("not_agent_identities") is True, "Prophetic callsigns must be archive-only")

if angels:
    records = angels.get("records", [])
    codes = [x.get("archive_callsign") for x in records]
    check(len(records) == 10, "Expected 10 commonly taught angel references")
    check(all(x.get("not_an_agent") and x.get("spawnable") is False for x in records), "Angelic references must never become agent profiles")
    check(all(codes) and len(set(codes)) == 10, "Angelic archive callsigns must be present and unique")
    check(angels.get("codename_policy", {}).get("not_agent_identities") is True, "Angelic callsigns must be archive-only")

if scriptures:
    sources = scriptures.get("sources", [])
    check([x.get("id") for x in sources] == ["quran","tawrah","zabur","injil"], "Scripture order must be Qur'an, Tawrah, Zabur, Injil")
    check(scriptures.get("priority_policy", {}).get("primary") == "Qur'an", "Qur'an must be primary")
    check(scriptures.get("priority_policy", {}).get("sunnah_is_fifth_revealed_book") is False, "Sunnah must remain separate from four books")
    check(all(x.get("purpose") and x.get("citation_format") for x in sources), "Each scripture needs purpose and citation guidance")

if packs_doc:
    packs = packs_doc.get("packs", [])
    policy = packs_doc.get("policy", {})
    check(len(packs) >= 2, "Expected at least GREENMAN and RAHMAH packs")
    check({x.get("pack_id") for x in packs} >= {"GREENMAN","RAHMAH"}, "Required mission pack IDs missing")
    check(all(len(x.get("members", [])) == 10 for x in packs), "Each starter pack must have ten role templates")
    check(policy.get("default_execution_mode") == "STANDARD", "Mission Pack policy must default to STANDARD execution")
    check(policy.get("execution_modes") == ["STANDARD", "FULL_BATTERIES_SWARM"], "Mission Pack execution modes mismatch")
    check(policy.get("full_batteries_swarm_minimum_primary_runs") == 10, "Full Batteries swarm primary-run target missing")
    check(policy.get("full_swarm_requires_explicit_selection") is True, "Full Batteries swarm must be explicitly selected")
    check(policy.get("standard_mode_has_no_ten_run_minimum") is True, "STANDARD mode must not inherit a ten-run minimum")
    check(policy.get("pack_members_are_reusable_role_templates_not_run_count") is True, "Mission Pack members must remain reusable role templates")
    check(all(p.get("full_swarm_minimum_primary_workers") == 10 for p in packs), "Each canonical Pack must define a ten-worker full-swarm target")
    check(policy.get("child_agents_per_parent_max") == 10, "Per-parent child cap missing")
    check(policy.get("default_max_delegation_child_levels") == 2, "Delegation depth default missing")
    check(policy.get("child_spawn_authority") == "Parent submits a bounded delegation request; MYLUFT authorizes, rejects, or narrows it.", "MYLUFT child-spawn authorization rule missing")

if protection_doc:
    interests = protection_doc.get("protected_interests", [])
    check(len(interests) >= 8, "Protection registry must define the protected-interest categories")
    check(protection_doc.get("doctrine") == "SEEK & DESTROY — Protecting What Should Be Protected", "Protection doctrine title mismatch")
    check(len(protection_doc.get("mission_cycle", [])) == 10, "Protection cycle must contain ten defined stages")
    check(protection_doc.get("review_policy", {}).get("no_claim_of_zero_risk") is True, "Protection policy must prohibit zero-risk claims")
    check(any("not concealment" in x.lower() for x in protection_doc.get("operating_principles", [])), "Protection registry must distinguish protection from concealment")
    check(len(protection_doc.get("prohibited_interpretations", [])) >= 5, "Protection registry must define prohibited interpretations")

if protection_schema and protection_doc:
    required_protection_fields = set(protection_doc.get("required_case_fields", []))
    schema_required_fields = set(protection_schema.get("required", []))
    check(required_protection_fields == schema_required_fields,
          "Protection Case schema base required fields must match protection-principles.required_case_fields")
    schema_statuses = set(protection_schema.get("properties", {}).get("status", {}).get("enum", []))
    registry_statuses = set(protection_doc.get("status_values", []))
    check(schema_statuses == registry_statuses,
          "Protection Case schema status enum must match protection-principles.status_values")
    status_requirements = protection_doc.get("status_requirements", {})
    check(set(status_requirements) == registry_statuses,
          "Protection Case status_requirements must define every status exactly once")
    for status, fields in status_requirements.items():
        check(isinstance(fields, list) and bool(fields),
              f"Protection Case status_requirements.{status} must be a non-empty field list")
        check(set(fields) <= set(protection_schema.get("properties", {})),
              f"Protection Case status_requirements.{status} contains fields missing from schema")
    approval_policy = protection_doc.get("approval_policy", {})
    check(approval_policy.get("runtime_identity_and_authority_checks_required") is True,
          "Protection Case approval policy must require runtime identity/authority verification")
    check(protection_doc.get("review_policy", {}).get("applied_controls_and_verification_required_for_protected_status") is True,
          "Protection Case policy must distinguish applied controls and verified protection")

if packs_doc:
    protection_policy = packs_doc.get("protection_policy", {})
    check(protection_policy.get("inherit_to_all_children") is True, "Mission Packs must inherit protection scope to child agents")
    check(protection_policy.get("authority_check_required") is True, "Mission Packs must require authority checks")
    check(all(p.get("protection_focus") and p.get("protection_rule") for p in packs_doc.get("packs", [])), "Every Mission Pack must define protection focus/rule")

if gates_doc:
    gates = gates_doc.get("gates", [])
    ids = [x.get("gate_id") for x in gates]
    check(len(gates) == 10, "Expected ten Angelic Gate software checkpoints")
    check(ids == [f"AG-{i:02d}" for i in range(1,11)], "Angelic Gate IDs must be AG-01 through AG-10")
    check(gates_doc.get("status") == "software_assurance_checkpoints_not_angels", "Angelic Gate must remain distinct from angel archive")
    gate_schema = load_json("schemas/gate-evaluation.schema.json")
    gate_schema_statuses = set(gate_schema.get("properties", {}).get("status", {}).get("enum", [])) if gate_schema else set()
    check(set(gates_doc.get("evaluation_states", [])) == gate_schema_statuses,
          "Angelic Gate registry evaluation_states must match Gate Evaluation schema status enum")
    rules = gates_doc.get("rules", {})
    check(rules.get("pass_requires_nonempty_evidence") is True,
          "Angelic Gate policy must require non-empty evidence for PASS")
    check(rules.get("conditional_requires_authorized_disposition") is True,
          "Angelic Gate policy must require authorized CONDITIONAL disposition")
    check(rules.get("not_applicable_requires_nonempty_reason") is True,
          "Angelic Gate policy must require non-empty NOT_APPLICABLE reason")
    check(rules.get("reviewer_must_be_independent_of_owner_for_final_verification") is True,
          "Angelic Gate policy must preserve independent final verification")

if tools_doc:
    providers = tools_doc.get("providers", [])
    proposed = tools_doc.get("proposed_tools", [])
    scripture_ids = set()
    for provider in providers:
        scripture_ids.update(provider.get("scripture_ids", []))
    check({"quran","tawrah","zabur","injil"} <= scripture_ids, "Tool catalogue must cover all four scriptures")
    check(len(proposed) >= 6, "Expected proposed scripture tool contracts")
    check(tools_doc.get("policy", {}).get("provider_credentials_server_side_only") is True, "Scripture provider credentials must remain server-side")
    check(tools_doc.get("policy", {}).get("these_are_not_claimed_as_connected_tools") is True, "Unconnected tools must not be represented as live integrations")

agent = (ROOT / "AGENTS.md").read_text(encoding="utf-8") if (ROOT / "AGENTS.md").exists() else ""
for token in ("THE SUBJECT","ROCKSOUL","MYLUFT","MOONWITNESS","THE BATTERIES","SEEK & DESTROY","PROTECTING WHAT SHOULD BE PROTECTED","ANGELIC GATE","scripture","PROTECTION PREFLIGHT"):
    check(token.casefold() in agent.casefold(), f"Missing system constitution principle: {token}")

for rel in REQUIRED:
    path = ROOT / rel
    if path.suffix != ".md" or not path.exists():
        continue
    content = path.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
        if target.startswith(("http://","https://","mailto:","#")):
            continue
        target_path = (path.parent / target.split("#",1)[0]).resolve()
        check(target_path.exists(), f"Broken local link in {rel}: {target}")

if ERRORS:
    print("\n".join("FAIL: " + item for item in ERRORS))
    print(f"Blueprint validation: FAILED ({len(ERRORS)} findings / {CHECKS} checks)")
    sys.exit(1)

print(f"Blueprint validation: {CHECKS}/{CHECKS} checks passed")
print(
    f"Registries: {len(roles_doc.get('roles', []))} roles / "
    f"{len(roles_doc.get('teams', []))} teams / "
    f"{len(prophets.get('records', []))} prophets / "
    f"{len(angels.get('records', []))} angel references / "
    f"{len(sources)} scriptures / "
    f"{len(packs_doc.get('packs', []))} packs / "
    f"{len(gates_doc.get('gates', []))} gates / "
    f"{len(roles_doc.get('roles', []))} portable role references / "
    f"{len(prophets.get('records', []))} portable prophet references / "
    f"{len(angels.get('records', []))} portable angel references"
)
