#!/usr/bin/env python3
"""Evidence module — validated proof records for dev-workflow quality gates.

Standard library only. Used by wf.py gates (dor/dod), set-status and finalize.
Records live in the WI spec folder:
  docs/specs/<WI>/review.json  — independent review record (fresh context)
  docs/specs/<WI>/results.json — executed test results tied to a git revision

Field specs are documented in kit/docs/evidence.md.
"""
from __future__ import annotations

import datetime as _dt
import re
import subprocess
from pathlib import Path

_PLACEHOLDER = re.compile(r"\{\{|\}\}|\bTODO\b|\bTBD\b")
_DECISION = re.compile(r"^\s*-\s*\*\*Decision:\*\*\s*(Approve|Request changes)\s*$", re.M)


def _clean(s):
    return bool(s) and not _PLACEHOLDER.search(str(s))


def approved(human_review_md: str, revision: str) -> bool:
    """True only for a single, explicit, dated, revision-bound Approve."""
    if not human_review_md:
        return False
    decisions = _DECISION.findall(human_review_md)
    if decisions != ["Approve"]:
        return False
    reviewer = re.search(r"\*\*Reviewer:\*\*\s*(.+)", human_review_md)
    date = re.search(r"\*\*Date:\*\*\s*(\d{4}-\d{2}-\d{2})", human_review_md)
    rev = re.search(r"\*\*Revision:\*\*\s*([0-9a-f]{7,40})", human_review_md)
    return bool(_clean(reviewer and reviewer.group(1)) and date and rev and rev.group(1) in revision)


def review_errors(project_root: Path, spec_dir: Path, revision: str, source_file=None) -> list[str]:
    """Errors for the independent-review record (P6: fresh context, never the implementer)."""
    errors: list[str] = []
    path = Path(source_file) if source_file else Path(spec_dir) / "review.json"
    if not path.exists():
        return ["missing review.json — review evidence required (no review ≠ review passed)"]
    import json

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"review.json is not valid JSON: {e}"]
    if data.get("verdict") not in ("Verified", "Changes Requested"):
        errors.append("review.json verdict must be Verified or Changes Requested")
    if data.get("reviewer") == data.get("implementer"):
        errors.append("reviewer must differ from implementer (separation of duties)")
    if data.get("fixer") and data.get("fixer") == data.get("reviewer"):
        errors.append("rejudge reviewer must differ from the fixer")
    if not _clean(data.get("reviewer")) or not _clean(data.get("implementer")):
        errors.append("review.json needs non-placeholder reviewer/implementer")
    # revision binding
    rev = data.get("revision", "")
    if rev not in (revision, revision[: len(rev)] if rev else None):
        errors.append(f"review.json revision {rev!r} does not match candidate {revision[:12]}")
    # working tree must still match the reviewed revision (GAP-29).
    # Evidence files themselves may be freshly regenerated at HEAD (uncommitted):
    # the natural flow is "commit code -> regenerate evidence at HEAD -> gate -> commit".
    dirty = [l for l in git(project_root, "status", "--porcelain", "-uno").splitlines()
             if "docs/specs/" not in l]
    if dirty:
        errors.append(f"working tree has uncommitted changes ({len(dirty)} file(s) outside the WI spec folder) — "
                      "approval is bound to a clean revision")
    return errors


def revision_of(project_root: Path) -> str:
    return git(project_root, "rev-parse", "HEAD")


def git(root: Path, *args) -> str:
    r = subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True)
    return r.stdout.strip()


def today() -> str:
    return _dt.date.today().isoformat()
