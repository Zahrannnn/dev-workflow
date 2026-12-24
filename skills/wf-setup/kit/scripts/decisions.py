#!/usr/bin/env python3
"""decisions.py — assistant-mode layer for the dev-workflow kit.

Two mechanisms that keep the workflow an ASSISTANT to software engineers,
not a replacement:

  B. Decision provenance — every non-obvious agent choice leaves a "why":
     options considered, what was chosen, why, what the human said.
     Feeds `wf.py brief` — a resumable, one-screen summary of what happened,
     what was decided, and what needs the human NOW.
  C. Learning from the human — the kit records the human's calls (Won't Fix
     verdicts, fork choices, rejected options) and, when a pattern repeats
     (>= quality.human_pattern_threshold, default 3), proposes promoting it
     to a convention. The workflow accumulates the ENGINEER'S judgment
     instead of replacing it.

Records live in .wf/evidence/ (git-committed with the WI branch):
  decisions.jsonl  append-only decision ledger
  human-calls.jsonl  append-only human judgment samples (learning input)

Standard library only.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

# ----------------------------------------------------------------------------- paths

def _ev_dir(root: Path) -> Path:
    d = root / ".wf" / "evidence"
    d.mkdir(parents=True, exist_ok=True)
    return d


def decisions_path(root: Path) -> Path:
    return _ev_dir(root) / "decisions.jsonl"


def human_calls_path(root: Path) -> Path:
    return _ev_dir(root) / "human-calls.jsonl"


def _append(path: Path, entry: dict) -> None:
    entry = {"ts": _now(), **entry}
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def _read_all(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def _now() -> str:
    import datetime
    return datetime.datetime.now().isoformat(timespec="seconds")


# ----------------------------------------------------------------------------- B: decision ledger

def record_decision(root: Path, wi: str, question: str, options: list[str],
                    chosen: str, rationale: str, by: str, human: bool) -> dict:
    """Log one non-obvious choice. Called by the agent AFTER a decision, or by
    wf.py ask after the human picks. human=True means the human made the call."""
    entry = {
        "wi": wi, "question": question, "options": options,
        "chosen": chosen, "rationale": rationale, "by": by, "human": human,
    }
    _append(decisions_path(root), entry)
    if human:
        _record_human_call(root, wi, question, chosen, options)
    return entry


def record_wont_fix(root: Path, wi: str, finding: str, verdict: str, note: str = "") -> None:
    """Human's Won't Fix / dispute verdicts are judgment samples — C's input."""
    _append(human_calls_path(root), {"wi": wi, "kind": "wont-fix",
                                     "finding": finding, "verdict": verdict, "note": note})


def _record_human_call(root: Path, wi: str, question: str, chosen: str, options: list[str]) -> None:
    _append(human_calls_path(root), {"wi": wi, "kind": "fork",
                                     "question": question, "chosen": chosen, "options": options})


def brief(root: Path, plan=None) -> list[str]:
    """One-screen resume: what happened, what was decided, what needs the human.

    Lines are returned already formatted. 'NEEDS YOU' items are decisions the
    agent made WITHOUT human input on questions that look consequential
    (heuristic: options were offered and rationale is short/absent).
    """
    lines = []
    decs = _read_all(decisions_path(root))
    calls = _read_all(human_calls_path(root))
    st = root / ".wf" / "state" / "active.json"
    mission = json.loads(st.read_text(encoding="utf-8")) if st.exists() else None

    if mission:
        lines.append(f"active mission: {mission.get('skill')} {mission.get('wi') or ''} (since {mission.get('started')})")
    if not decs and not calls:
        lines.append("no decisions recorded yet")
        return lines

    if decs:
        lines.append(f"decisions: {len(decs)} recorded")
        for d in decs[-5:]:
            tag = "HUMAN" if d.get("human") else "AGENT"
            lines.append(f"  [{tag}] {d.get('wi')} — {d.get('question')} -> {d.get('chosen')} ({d.get('by')})")
        unreviewed = [d for d in decs if not d.get("human")]
        needs = [d for d in unreviewed if d.get("options") and len(str(d.get("rationale", ""))) < 40]
        lines.append(f"  agent-made without you: {len(unreviewed)}"
                     + (f" — {len(needs)} look consequential (NEEDS YOU)" if needs else ""))
        for d in needs:
            lines.append(f"    NEEDS YOU: {d.get('wi')} — {d.get('question')} "
                         f"(agent chose '{d.get('chosen')}'; options: {', '.join(d.get('options', []))})")
    if calls:
        lines.append(f"human judgment samples: {len(calls)} (learning input)")
    lines.extend(pattern_scan(root))
    return lines


# ----------------------------------------------------------------------------- C: learning from the human

PATTERN_KEYS = ("chosen", "verdict")


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", str(s).lower()).strip()


def pattern_scan(root: Path) -> list[str]:
    """Find repeated human choices. >= threshold occurrences of the same
    question-normalized -> same answer => propose a convention."""
    calls = _read_all(human_calls_path(root))
    cfg = {}
    p = root / ".wf" / "config.json"
    if p.exists():
        try:
            cfg = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cfg = {}
    thr = (cfg.get("quality", {}) or {}).get("human_pattern_threshold", 3)

    groups: dict[tuple[str, str], list[dict]] = {}
    for c in calls:
        q = _norm(c.get("question", c.get("kind", "")))
        for k in PATTERN_KEYS:
            if c.get(k):
                groups.setdefault((q, _norm(c[k])), []).append(c)
    out = []
    for (q, a), items in sorted(groups.items()):
        if len(items) >= thr:
            out.append(f"  PATTERN: you chose '{a}' for '{q}' {len(items)}x — "
                       f"promote to a convention? (wf-adr or conventions/ Lessons)")
    return out


def pattern_report(root: Path) -> list[dict]:
    """Machine-readable patterns for tests / the finalize skill."""
    calls = _read_all(human_calls_path(root))
    cfg = {}
    p = root / ".wf" / "config.json"
    if p.exists():
        try:
            cfg = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cfg = {}
    thr = (cfg.get("quality", {}) or {}).get("human_pattern_threshold", 3)
    groups: dict[tuple[str, str], list[dict]] = {}
    for c in calls:
        q = _norm(c.get("question", c.get("kind", "")))
        for k in PATTERN_KEYS:
            if c.get(k):
                groups.setdefault((q, _norm(c[k])), []).append(c)
    return [{"question": q, "choice": a, "count": len(v)}
            for (q, a), v in groups.items() if len(v) >= thr]


# ----------------------------------------------------------------------------- CLI

def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog="decisions.py", description="assistant-mode layer: decision provenance + human learning")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("record"); p.add_argument("--wi", required=True); p.add_argument("--question", required=True)
    p.add_argument("--options", default=""); p.add_argument("--chosen", required=True); p.add_argument("--rationale", default="")
    p.add_argument("--by", required=True); p.add_argument("--human", action="store_true"); p.set_defaults(fn="record")
    p = sp.add_parser("wont-fix"); p.add_argument("--wi", required=True); p.add_argument("--finding", required=True)
    p.add_argument("--verdict", required=True); p.add_argument("--note", default=""); p.set_defaults(fn="wontfix")
    p = sp.add_parser("brief"); p.set_defaults(fn="brief")
    p = sp.add_parser("patterns"); p.set_defaults(fn="patterns")

    a = ap.parse_args(argv)
    root = Path.cwd()

    if a.fn == "record":
        opts = [o.strip() for o in a.options.split("|") if o.strip()]
        record_decision(root, a.wi, a.question, opts, a.chosen, a.rationale, a.by, a.human)
        print(f"decision recorded: {a.wi} — {a.question} -> {a.chosen} ({'human' if a.human else 'agent'})")
    elif a.fn == "wontfix":
        record_wont_fix(root, a.wi, a.finding, a.verdict, a.note)
        print(f"human call recorded: {a.finding} -> {a.verdict}")
    elif a.fn == "brief":
        for line in brief(root):
            print(line)
    elif a.fn == "patterns":
        for pat in pattern_report(root):
            print(f"PATTERN {pat['count']}x: '{pat['choice']}' for '{pat['question']}'")


if __name__ == "__main__":
    main()
