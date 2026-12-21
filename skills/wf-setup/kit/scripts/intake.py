#!/usr/bin/env python3
"""intake.py — adaptive workflow routing + change-request impact analysis.

Closes the "one-size-fits-all SDLC" gap: small/quick tasks should not pay the full
Work-Item ceremony, while risky changes need *more* checks, not the same ones.

CLI (run from the project root):
    python .wf/scripts/intake.py route --type <task-type> --risk <low|medium|high>
        [--impact <low|medium|high>] [--reversible] [--json]
    python .wf/scripts/intake.py impact --wi <WI>          # who is affected by a change
    python .wf/scripts/intake.py estimate --wi <WI>        # capacity/effort estimate
    python .wf/scripts/intake.py brownfield                # inventory an existing project

Routing matrix (type -> mode):
    quick      -> Quick     : understand -> execute -> verify -> report
    bug        -> Standard  : reproduce-first, regression test mandatory
    hotfix     -> Hotfix    : incident class, targeted verification, rollback readiness
    refactor   -> Refactor  : characterization tests before behavior change
    migration  -> Migration : rehearsal + backup + rollback + integrity checks
    feature    -> Feature   : full WI lifecycle (spec -> TDD -> review -> approve)

Risk/impact/irreversibility can escalate a mode (never de-escalate below the
type's floor). Standard library only; reads docs/03-product/implementation-plan.md
for impact/estimate.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path.cwd()
PLAN = ROOT / "docs" / "03-product" / "implementation-plan.md"

MODE_FLOOR = {
    "quick": "Quick",
    "bug": "Standard",
    "hotfix": "Hotfix",
    "refactor": "Refactor",
    "migration": "Migration",
    "feature": "Feature",
}
MODE_ORDER = ["Quick", "Standard", "Hotfix", "Refactor", "Migration", "Feature"]

MODE_REQUIREMENTS = {
    "Quick": ["restate goal", "verify change for real", "report evidence"],
    "Standard": MODE_FLOOR and ["reproduce first (failing test)", "root-cause note", "regression test added", "full self-check"],
    "Hotfix": ["incident class recorded", "minimal safe change (scope guard)", "targeted verification of the incident", "rollback plan ready", "post-incident review scheduled"],
    "Refactor": ["characterization tests capture current behavior", "no public contract change (or ADR)", "behavior-preservation diff review", "full suite green before/after"],
    "Migration": ["migration rehearsal on copy of data", "backup verified restorable", "forward-recovery or rollback script", "post-migration integrity checks"],
    "Feature": ["DoR-passed spec", "TDD red->green", "independent review (fresh context)", "human approval bound to revision", "DoD gate"],
}


def _load_plan():
    if not PLAN.exists():
        return None, {}
    text = PLAN.read_text(encoding="utf-8")
    cfg = {}
    cpath = ROOT / ".wf" / "config.json"
    if cpath.exists():
        try:
            cfg = json.loads(cpath.read_text(encoding="utf-8"))
        except Exception:
            cfg = {}
    return text, cfg


def _wis(text):
    """[(wi_id, title, module, deps, status)] parsed from the plan."""
    out = []
    for m in re.finditer(r"^##\s+(WI-\d+[-\w]*)\s+—\s+(.+)$", text, re.M):
        wid, title = m.group(1), m.group(2).strip()
        block = text[m.end(): text.find("\n## ", m.end()) if "\n## " in text[m.end():] else len(text)]
        mod = re.search(r"\*\*Module:\*\*\s*(\w+)", block)
        deps = re.search(r"\*\*Depends on:\*\*\s*([^\n·]+)", block)
        st = re.search(r"\*\*Status:\*\*\s*(\w[\w ]*?)\s*·", block)
        out.append(dict(id=wid, title=title, module=mod.group(1) if mod else "",
                        deps=[d.strip() for d in (deps.group(1).split(",") if deps else []) if d.strip() and d.strip() != "—"],
                        status=st.group(1).strip() if st else ""))
    return out


def cmd_route(a):
    t = (a.type or "").lower()
    if t not in MODE_FLOOR:
        print(f"FAIL unknown task type {t!r} — expected one of: {', '.join(sorted(MODE_FLOOR))}")
        return 1
    mode = MODE_FLOOR[t]
    level = MODE_ORDER.index(mode)
    if a.risk == "high" and level < MODE_ORDER.index("Standard"):
        mode, level = "Standard", MODE_ORDER.index("Standard")
    if a.impact == "high" and level < MODE_ORDER.index("Refactor"):
        mode, level = "Refactor", MODE_ORDER.index("Refactor")
    if a.irreversible and level < MODE_ORDER.index("Migration"):
        # irreversible change: at minimum rehearsal + rollback thinking
        if t in ("bug", "hotfix"):
            mode = "Hotfix" if MODE_ORDER.index("Hotfix") > level else mode
        else:
            mode, level = "Migration", MODE_ORDER.index("Migration")
    reqs = MODE_REQUIREMENTS[mode]
    result = dict(type=t, risk=a.risk, impact=a.impact, irreversible=a.irreversible,
                  mode=mode, requirements=reqs,
                  note=f"Escalated from {MODE_FLOOR[t]}: risk={a.risk}, impact={a.impact}, irreversible={a.irreversible}"
                       if mode != MODE_FLOOR[t] else "Type floor applies")
    if a.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"route: {t} -> mode {mode}")
        print(f"  {result['note']}")
        print("  required steps:")
        for r in reqs:
            print(f"   - {r}")
    return 0


def cmd_impact(a):
    text, _ = _load_plan()
    if text is None:
        print("FAIL no implementation plan found (docs/03-product/implementation-plan.md)")
        return 1
    wis = _wis(text)
    target = next((w for w in wis if w["id"].startswith(a.wi)), None)
    if not target:
        print(f"FAIL work item {a.wi} not found in the plan")
        return 1
    # downstream: who depends (directly or transitively) on the target
    dependents, frontier = [], [target["id"]]
    seen = set()
    while frontier:
        cur = frontier.pop()
        for w in wis:
            if w["id"] in seen:
                continue
            if cur in [d.split("-")[0] + "-" + d.split("-")[1] if len(d.split("-")) > 1 else d for d in w["deps"]] or any(cur.startswith(d) for d in w["deps"]):
                seen.add(w["id"])
                dependents.append(w)
                frontier.append(w["id"])
    print(f"impact of {target['id']} ({target['title']}):")
    print(f"  module: {target['module']}  status: {target['status']}")
    if dependents:
        print(f"  downstream work items needing regression/re-review ({len(dependents)}):")
        for w in dependents:
            print(f"   - {w['id']} ({w['title']}) — {w['status']}")
    else:
        print("  no downstream dependents")
    print("  change-request checklist:")
    for c in ["affected FRs/ACs re-verified", "stale TCs re-run or retired", "approvals re-confirmed or invalidated",
              "estimate delta recorded"]:
        print(f"   - {c}")
    return 0


def cmd_estimate(a):
    text, cfg = _load_plan()
    if text is None:
        print("FAIL no implementation plan found")
        return 1
    wis = _wis(text)
    target = next((w for w in wis if w["id"].startswith(a.wi)), None)
    if not target:
        print(f"FAIL work item {a.wi} not found in the plan")
        return 1
    tasks = re.findall(r"^\|\s*" + re.escape(target["id"].split("-")[0] + "-" + target["id"].split("-")[1]) + r"\.T\d+\s*\|([^|\n]*)\|", text, re.M)
    # simpler: count task rows in this WI's block
    m = re.search(r"^##\s+" + re.escape(target["id"]) + r".*?(?=^##\s|\Z)", text, re.M | re.S)
    n_tasks = len(re.findall(r"^\|\s*WI-\d+\.T\d+\s*\|", m.group(0), re.M)) if m else 0
    size = "S" if n_tasks <= 2 else ("M" if n_tasks <= 5 else "L")
    hours = {"S": 4, "M": 10, "L": 20}[size] * (1.5 if target["deps"] else 1.0)
    print(f"estimate {target['id']}: {n_tasks} task(s) -> size {size}, ~{hours:.0f}h "
          f"(risk-adjusted x1.5 for {len(target['deps'])} dependency(ies))" if target["deps"] else
          f"estimate {target['id']}: {n_tasks} task(s) -> size {size}, ~{hours:.0f}h")
    return 0


def cmd_brownfield(a):
    found = []
    for name, pats in {
        "git history": [".git"],
        "package manifest": ["package.json", "requirements.txt", "pyproject.toml", "*.csproj", "pom.xml", "go.mod"],
        "tests": ["tests", "test", "e2e", "**/*.test.*"],
        "CI": [".github/workflows", ".gitlab-ci.yml", "Jenkinsfile"],
        "docker": ["Dockerfile", "docker-compose.yml"],
        "wf plan": ["docs/03-product/implementation-plan.md"],
    }.items():
        if any((ROOT / p).exists() or list(ROOT.glob(p)) for p in pats):
            found.append(name)
    print("brownfield discovery inventory:")
    for f in found:
        print(f"  + {f}")
    missing = {"tests": "establish a characterization baseline before refactoring",
               "CI": "wire wf.py check into CI before trusting local-only greens",
               "wf plan": "reverse-engineer an implementation plan (wf-impl-plan --replan) before new WIs"}
    for k, v in missing.items():
        if k not in found:
            print(f"  ! {v}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("route")
    r.add_argument("--type", required=True)
    r.add_argument("--risk", default="medium", choices=["low", "medium", "high"])
    r.add_argument("--impact", default="low", choices=["low", "medium", "high"])
    r.add_argument("--irreversible", action="store_true", default=False,
                   help="mark the change as hard to reverse (escalates the mode)")
    r.add_argument("--json", action="store_true")
    r.set_defaults(fn=cmd_route)
    i = sub.add_parser("impact")
    i.add_argument("--wi", required=True)
    i.set_defaults(fn=cmd_impact)
    e = sub.add_parser("estimate")
    e.add_argument("--wi", required=True)
    e.set_defaults(fn=cmd_estimate)
    b = sub.add_parser("brownfield")
    b.set_defaults(fn=cmd_brownfield)
    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
