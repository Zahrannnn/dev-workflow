#!/usr/bin/env python3
"""Install the dev-workflow skills for any AI coding tool (CR4: portable, shareable).

Claude Code users should prefer the plugin (see README). This installer copies the wf-* skills
(open Agent Skills format: <skill>/SKILL.md) into the skills folder each tool reads.

Examples
  python install.py --list
  python install.py --tool agents              # ~/.agents/skills (shared by several tools)
  python install.py --tool codex --tool cursor
  python install.py --tool claude              # Claude Code without the plugin (+ sub-agents)
  python install.py --dest /some/skills/dir    # any other tool
  python install.py --project ../my-app        # vendor into a repo: <repo>/.agents/skills
  python install.py --tool agents --uninstall

Tool folders change over time; if your tool reads skills elsewhere, use --dest and check its docs.
"""
import argparse
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE / "skills"
AGENTS = HERE / "agents"
HOME = Path.home()

TARGETS = {
    "agents":   HOME / ".agents" / "skills",             # cross-tool location (used by several agents)
    "claude":   HOME / ".claude" / "skills",
    "codex":    HOME / ".codex" / "skills",
    "cursor":   HOME / ".cursor" / "skills",
    "gemini":   HOME / ".gemini" / "skills",
    "copilot":  HOME / ".copilot" / "skills",
    "opencode": HOME / ".config" / "opencode" / "skills",
}
PROJECT_TARGETS = {"agents": ".agents/skills", "claude": ".claude/skills", "github": ".github/skills"}


def skill_dirs():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").exists())


def copy_skills(dest: Path, uninstall=False):
    dest.mkdir(parents=True, exist_ok=True)
    n = 0
    for s in skill_dirs():
        t = dest / s.name
        if t.exists():
            shutil.rmtree(t)
        if not uninstall:
            shutil.copytree(s, t, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.lock"))
        n += 1
    print(f"{'removed' if uninstall else 'installed'} {n} skills {'from' if uninstall else 'into'} {dest}")


def copy_claude_agents(dest: Path, uninstall=False):
    dest.mkdir(parents=True, exist_ok=True)
    for a in sorted(AGENTS.glob("*.md")):
        t = dest / a.name
        if uninstall:
            if t.exists():
                t.unlink()
        else:
            shutil.copy2(a, t)
    print(f"{'removed' if uninstall else 'installed'} sub-agents {'from' if uninstall else 'into'} {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tool", action="append", choices=sorted(TARGETS) + ["all"], help="target tool (repeatable)")
    ap.add_argument("--dest", help="custom skills directory")
    ap.add_argument("--project", help="vendor the skills into this project repository")
    ap.add_argument("--project-targets", default="agents", help="comma list of: agents, claude, github (with --project)")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()

    if a.list or not (a.tool or a.dest or a.project):
        print("Skills:", ", ".join(s.name for s in skill_dirs()))
        print("User-level targets:")
        for k, v in TARGETS.items():
            print(f"  {k:9} {v}")
        print("Project targets (--project <repo>):", ", ".join(f"{k}={v}" for k, v in PROJECT_TARGETS.items()))
        return 0
    tools = sorted(TARGETS) if a.tool and "all" in a.tool else (a.tool or [])
    for t in tools:
        copy_skills(TARGETS[t], a.uninstall)
        if t == "claude":
            copy_claude_agents(HOME / ".claude" / "agents", a.uninstall)
    if a.dest:
        copy_skills(Path(a.dest).expanduser(), a.uninstall)
    if a.project:
        repo = Path(a.project).expanduser().resolve()
        if not repo.is_dir():
            print(f"ERROR: {repo} is not a directory", file=sys.stderr)
            return 1
        for t in [x.strip() for x in a.project_targets.split(",") if x.strip()]:
            copy_skills(repo / PROJECT_TARGETS.get(t, t), a.uninstall)
    if tools and not a.uninstall:
        print("\nNext: open your project (a cloned boilerplate) in your AI tool and run: wf-setup <project-name>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
