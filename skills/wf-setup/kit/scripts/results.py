#!/usr/bin/env python3
"""results.py — validate executed test-results evidence for a Work Item.

Closes the "false positive coverage" gap: a TC counts as verified only when a
real test execution (JUnit XML) or recorded manual evidence is tied to the
exact candidate revision.

Run from anywhere:
    python results.py validate <spec-dir> --revision <sha>

Reads:
  <spec-dir>/test-cases.md   TC table (TC ID / Level columns)
  <spec-dir>/results.json    evidence record (see kit/docs/results.md)
  <project-root>/.wf/config.json  quality.coverage_threshold (optional)

Exits 0 with "PASS" when the evidence is complete; exits 1 printing FAIL lines.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

TS = re.compile(r"^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}")


def _tc_rows(text: str):
    rows = []
    header = None
    for line in text.splitlines():
        if line.startswith("|") and line.count("|") >= 3:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                if any(h.lower() == "tc id" for h in cells):
                    header = [h.lower() for h in cells]
                continue
            if set("".join(cells)) <= set("-: "):
                continue
            if header:
                rows.append({h: (cells[i] if i < len(cells) else "") for i, h in enumerate(header)})
    return rows


def _junit_cases(xml_paths, root: Path):
    """name -> dict(status=..., flaky=bool) for every testcase in every file."""
    out = {}
    for rel in xml_paths:
        p = Path(rel) if Path(rel).is_absolute() else root / rel
        if not p.exists():
            continue
        try:
            tree = ET.parse(p)
        except ET.ParseError:
            continue
        for tc in tree.iter("testcase"):
            name = tc.get("name", "")
            status = "pass"
            flaky = False
            for child in tc:
                if child.tag in ("failure", "error"):
                    status = "fail"
                elif child.tag == "skipped":
                    status = "skip"
                elif child.tag == "flaky" or (child.tag == "properties" and
                                              any((p2.get("name") or "").lower() == "flaky" for p2 in child)):
                    flaky = True
            if name:
                out[name] = {"status": status, "flaky": flaky}
    return out


def validate(directory: Path, revision: str, quality: dict) -> list[str]:
    problems: list[str] = []
    d = Path(directory)
    spec_root = d.parent.parent  # docs/specs/<WI> -> project root

    tc_path = d / "test-cases.md"
    if not tc_path.exists():
        return [f"missing {tc_path.name}"]
    rows = _tc_rows(tc_path.read_text(encoding="utf-8"))
    if not rows:
        return ["test-cases.md has no TC table"]

    res_path = d / "results.json"
    if not res_path.exists():
        return ["missing results.json — executed-results evidence is required (never-tested ≠ passed)"]
    try:
        res = json.loads(res_path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"results.json is not valid JSON: {e}"]

    rev = str(res.get("revision", ""))
    if rev != revision and (len(rev) < 7 or revision.startswith(rev) is False):
        problems.append(f"results.json revision {rev[:12]!r} does not match candidate {revision[:12]}")

    junit = res.get("junit", [])
    cases = _junit_cases(junit, spec_root) if junit else {}
    missing_files = [j for j in junit if not ((spec_root / j) if not Path(j).is_absolute() else Path(j)).exists()]
    for j in missing_files:
        problems.append(f"junit report not found: {j}")

    manual = res.get("manual_evidence", {}) or {}
    for r in rows:
        tc = (r.get("tc id") or "").strip()
        level = (r.get("level") or "").strip().lower()
        if not tc:
            continue
        if "manual" in level:
            ev = manual.get(tc)
            if not isinstance(ev, dict):
                problems.append(f"{tc} is manual with no recorded evidence in results.json")
                continue
            if ev.get("result", "pass").lower() != "pass":
                problems.append(f"{tc} manual evidence result is {ev.get('result')!r}")
            for k in ("expected", "actual", "timestamp", "artifact"):
                if not str(ev.get(k, "")).strip():
                    problems.append(f"{tc} manual evidence missing '{k}'")
            if not TS.match(str(ev.get("timestamp", ""))):
                problems.append(f"{tc} manual evidence timestamp must be ISO-like (YYYY-MM-DDTHH:MM)")
            art = ev.get("artifact", "")
            if art and not (d / art).exists():
                problems.append(f"{tc} evidence artifact not found: docs/specs/{d.name}/{art}")
        else:
            hits = [n for n in cases if tc in n]
            if not hits:
                problems.append(f"{tc} ({level or 'level?'}) not executed in any junit report")
                continue
            for n in hits:
                st = cases[n]
                if st["flaky"]:
                    problems.append(f"{tc} is flaky ({n}) — quarantine or stabilize before DoD")
                if st["status"] == "skip":
                    problems.append(f"{tc} was skipped ({n}) — skipped is not verified")
                elif st["status"] != "pass":
                    problems.append(f"{tc} failed in {n}")

    # coverage enforcement (GAP-24)
    threshold = float(quality.get("coverage_threshold", 0) or 0)
    if threshold > 0:
        cov = res.get("coverage") or {}
        overall = cov.get("overall")
        if overall is None:
            problems.append(f"coverage not reported in results.json (threshold {threshold}%)")
        elif float(overall) < threshold:
            problems.append(f"coverage {overall}% < threshold {threshold}%")

    # TDD provenance (GAP-23) — validated when present; set quality.require_tdd_evidence to enforce
    tdd = res.get("tdd") or {}
    for tc, prov in tdd.items():
        if not isinstance(prov, dict):
            continue
        for phase in ("red", "green"):
            ref = prov.get(phase)
            if ref and not (d / ref).exists() and not (spec_root / ref).exists():
                problems.append(f"{tc} tdd {phase} evidence not found: {ref}")
    if quality.get("require_tdd_evidence"):
        for r in rows:
            tc = (r.get("tc id") or "").strip()
            level = (r.get("level") or "").strip().lower()
            if tc and "manual" not in level and (tc not in tdd or not tdd[tc].get("red")):
                problems.append(f"{tc} has no TDD red→green provenance (quality.require_tdd_evidence)")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate")
    v.add_argument("directory")
    v.add_argument("--revision", required=True)
    v.add_argument("--config", default=None, help="path to .wf/config.json (default: discovered)")
    args = ap.parse_args(argv)

    d = Path(args.directory).resolve()
    quality = {}
    cfg_path = Path(args.config) if args.config else d.parent.parent / ".wf" / "config.json"
    if cfg_path.exists():
        try:
            quality = (json.loads(cfg_path.read_text(encoding="utf-8")) or {}).get("quality", {})
        except Exception:
            pass
    problems = validate(d, args.revision, quality)
    for p in problems:
        print(f"FAIL {p}")
    print(f"results evidence: {'PASS' if not problems else f'{len(problems)} problem(s)'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
