#!/usr/bin/env python3
"""Check contracts/v1/glossary/terms.json.

Errors (exit 1): schema violations, duplicate IDs, unresolved term references,
contract_refs naming rules that do not exist.
Report only (draft): rule pointers and metrics in core-ruleset.json that no
concept covers, and labels shared by several concepts.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
V1 = HERE.parent


def main() -> int:
    terms = json.loads((HERE / "terms.json").read_text(encoding="utf-8"))
    schema = json.loads((HERE / "glossary.schema.json").read_text(encoding="utf-8"))
    ruleset = json.loads((V1 / "baseline" / "core-ruleset.json").read_text(encoding="utf-8"))
    errors = []

    try:
        import jsonschema
        for e in jsonschema.Draft202012Validator(schema).iter_errors(terms):
            errors.append(f"schema: {'/'.join(map(str, e.path))}: {e.message}")
    except ImportError:
        print("note: jsonschema not installed; schema check skipped")

    concepts = terms["concepts"]
    ids = [c["id"] for c in concepts]
    for dup in {i for i in ids if ids.count(i) > 1}:
        errors.append(f"duplicate id: {dup}")
    known = set(ids)
    rule_ids = {r["id"] for r in ruleset["rules"]}

    catalog_refs = set()

    def walk(x):
        if isinstance(x, dict):
            r = x.get("ref")
            if isinstance(r, dict) and r.get("scope") == "catalog":
                catalog_refs.add((r.get("kind"), r.get("pointer")))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(ruleset)
    covered = set()
    labels = defaultdict(set)
    for c in concepts:
        for ref in c.get("not_to_confuse_with", []) + [c.get("broader"), c.get("deprecated_by")]:
            if ref and ref not in known:
                errors.append(f"{c['id']}: unknown term reference {ref}")
        for ref in c["contract_refs"]:
            if ref.startswith("rule.") and ref not in rule_ids:
                errors.append(f"{c['id']}: unknown rule {ref}")
            if ref.startswith("catalog:"):
                _, kind, ptr = ref.split(":", 2)
                if ptr != "/id" and (kind, ptr) not in catalog_refs:
                    errors.append(f"{c['id']}: {ref} is not referenced by any rule")
            covered.add(ref.split(":")[-1])
        for label in [c["pref_label"], *c["alt_labels"]]:
            labels[label.lower()].add(c["id"])

    text = json.dumps(ruleset)
    pointers = set(re.findall(r'"pointer": "([^"]+)"', text)) - {"/id", "/catalog_item_id"}
    metrics = set(re.findall(r'"metric": "([^"]+)"', text))
    uncovered = sorted(p for p in pointers | metrics if p not in covered)

    print(f"{len(concepts)} concepts; {len(pointers | metrics) - len(uncovered)}/{len(pointers | metrics)} ruleset pointers+metrics covered")
    if uncovered:
        print("uncovered (report only): " + ", ".join(uncovered))
    ambiguous = {k: sorted(v) for k, v in labels.items() if len(v) > 1}
    print(f"{len(ambiguous)} labels map to more than one concept (expected; these are the trap):")
    for label, targets in sorted(ambiguous.items()):
        print(f"  {label!r} -> {', '.join(targets)}")

    for e in errors:
        print("ERROR " + e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
