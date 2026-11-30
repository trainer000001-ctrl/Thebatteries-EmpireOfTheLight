#!/usr/bin/env python3
"""Validate registries, schemas, core docs, and local Markdown links."""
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

required = [
    "AGENTS.md", "README.md", "docs/00-EMPIRE-CHARTER.md",
    "docs/01-PRODUCT-BLUEPRINT.md", "docs/02-ORCHESTRATION.md",
    "docs/03-KNOWLEDGE-GOVERNANCE.md", "docs/04-ROADMAP.md",
    "data/asmaul-husna-role-registry.json", "data/prophetic-legacy.json",
    "data/angelic-reference.json", "data/scripture-register.json",
]
for rel in required:
    check((ROOT / rel).is_file(), f"Missing required file: {rel}")

json_files = list((ROOT / "data").glob("*.json")) + list((ROOT / "schemas").glob("*.json"))
for path in json_files:
    try:
        json.loads(path.read_text(encoding="utf-8"))
        check(True, f"{path.relative_to(ROOT)} parses")
    except Exception as exc:
        check(False, f"{path.relative_to(ROOT)} invalid: {exc}")

roles_doc = load_json("data/asmaul-husna-role-registry.json")
if roles_doc:
    roles = roles_doc.get("roles", [])
    nums = [x.get("number") for x in roles]
    ids = [x.get("functional_role_id") for x in roles]
    teams = roles_doc.get("teams", [])
    check(len(roles) == 99, "Expected 99 specialist roles")
    check(nums == list(range(1, 100)), "Role numbering must cover 1..99 exactly")
    check(len(set(ids)) == 99, "Functional role IDs must be unique")
    check(len(teams) == 11 and all(t.get("role_count") == 9 for t in teams), "Expected 11 teams with 9 roles each")
    check(roles_doc.get("runtime_policy", {}).get("minimum_actual_subagents") == 10, "Minimum 10 actual sub-agents policy missing")
    check(all(x.get("inspiration_reference_only") for x in roles), "Asma references must remain inspiration-only")
    by_num = {x["number"]: x["transliteration"] for x in roles}
    anchors = {67:"Al-Ahad",68:"As-Samad",69:"Al-Qadir",71:"Al-Muqaddim",72:"Al-Mu'akhkhir",73:"Al-Awwal",74:"Al-Akhir"}
    check(all(by_num.get(n) == v for n,v in anchors.items()), "Owner-requested numbering anchors changed")

prophets = load_json("data/prophetic-legacy.json")
if prophets:
    records = prophets.get("records", [])
    check(len(records) == 25, "Expected 25 commonly taught prophet references")
    check(records[-1].get("name") == "Muhammad ﷺ", "Muhammad ﷺ must be final in this selected list")
    check(all(x.get("not_agent") for x in records), "Prophets must never be agent profiles")

angels = load_json("data/angelic-reference.json")
if angels:
    records = angels.get("records", [])
    check(len(records) == 10, "Expected 10 angelic reference records")
    check(all(x.get("not_an_agent") for x in records), "Angelic references must never be agents")
    check(any("Izrail" in x.get("name","") for x in records), "Malak al-Mawt qualification record is missing")

scriptures = load_json("data/scripture-register.json")
if scriptures:
    sources = scriptures.get("sources", [])
    check([x.get("id") for x in sources] == ["quran","tawrah","zabur","injil"], "Scripture priority/order must be Qur'an, Tawrah, Zabur, Injil")
    check(scriptures.get("priority_policy", {}).get("primary") == "Qur'an", "Qur'an must be primary")
    check(scriptures.get("priority_policy", {}).get("sunnah_is_fifth_revealed_book") is False, "Sunnah must remain separate from four revealed books")

for rel in required:
    path = ROOT / rel
    if path.suffix != ".md" or not path.exists():
        continue
    content = path.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
        if target.startswith(("http://","https://","mailto:","#")):
            continue
        check((path.parent / target.split("#",1)[0]).resolve().exists(), f"Broken local link in {rel}: {target}")

agent = (ROOT / "AGENTS.md").read_text(encoding="utf-8") if (ROOT / "AGENTS.md").exists() else ""
for token in ("ROCKSOUL","MYLUFT","TaskOS","atomic"):
    check(token.casefold() in agent.casefold(), f"Missing operating principle: {token}")

if ERRORS:
    print("\n".join("FAIL: "+x for x in ERRORS))
    print(f"Blueprint validation: FAILED ({len(ERRORS)} findings / {CHECKS} checks)")
    sys.exit(1)
print(f"Blueprint validation: {CHECKS}/{CHECKS} checks passed")
print(f"Registries: {len(roles_doc.get('roles',[]))} role refs / {len(prophets.get('records',[]))} prophets / {len(angels.get('records',[]))} angel refs / {len(scriptures.get('sources',[]))} scriptures")
