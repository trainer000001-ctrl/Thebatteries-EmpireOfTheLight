#!/usr/bin/env python3
"""Validate THE SUBJECT blueprint, registries, schemas, and local Markdown links."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
CHECKS = 0

def check(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        ERRORS.append(message)

def load_json(rel):
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception as exc:
        ERRORS.append(f"{rel}: invalid JSON: {exc}")
        return None

REQUIRED = [
    "AGENTS.md", "README.md",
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
    "schemas/agent-work-order.schema.json", "schemas/task.schema.json",
    "schemas/knowledge-source.schema.json", "schemas/subject-brief.schema.json",
    "schemas/mission-pack.schema.json", "schemas/gate-evaluation.schema.json", "schemas/protection-case.schema.json",
    "schemas/protection-case.schema.json", "data/protection-principles.json",
    "docs/13-PROTECTION-DOCTRINE.md",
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

roles_doc = load_json("data/asmaul-husna-role-registry.json")
prophets = load_json("data/prophetic-legacy.json")
angels = load_json("data/angelic-reference.json")
scriptures = load_json("data/scripture-register.json")
packs_doc = load_json("data/mission-pack-registry.json")
protection_doc = load_json("data/protection-principles.json")
protection_schema = load_json("schemas/protection-case.schema.json")
gates_doc = load_json("data/angelic-gate-registry.json")
tools_doc = load_json("data/scripture-tools-registry.json")

if roles_doc:
    roles = roles_doc.get("roles", [])
    nums = [x.get("number") for x in roles]
    ids = [x.get("functional_role_id") for x in roles]
    teams = roles_doc.get("teams", [])
    check(len(roles) == 99, "Expected 99 specialist role references")
    check(nums == list(range(1, 100)), "Role numbers must cover 1..99 in order")
    check(len(set(ids)) == 99, "Functional role IDs must be unique")
    check(len(teams) == 11 and all(t.get("role_count") == 9 for t in teams), "Expected 11 teams with 9 roles each")
    check(roles_doc.get("runtime_policy", {}).get("minimum_actual_subagents") == 10, "Minimum 10 actual sub-agents policy missing")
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
    check(policy.get("minimum_primary_actual_subagents") == 10, "Primary swarm minimum missing")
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

if protection_schema:
    required_protection_fields = {"case_id","subject_id","owner_or_steward","protected_interests","authority_basis","scope","threat_model","planned_controls","prohibited_side_effects","verification_plan","recovery_plan","status"}
    check(required_protection_fields <= set(protection_schema.get("required", [])), "Protection Case schema is missing required protection fields")
    check(protection_schema.get("properties", {}).get("status", {}).get("enum") is not None, "Protection Case schema must define explicit lifecycle states")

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
    f"{len(gates_doc.get('gates', []))} gates"
)
