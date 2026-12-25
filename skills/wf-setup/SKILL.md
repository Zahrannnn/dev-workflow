---
name: wf-setup
description: Step 0 of the dev-workflow. Initialises the spec-driven + test-driven workflow inside a freshly cloned boilerplate repository (copies the .wf kit, creates the docs structure and fixed/variable docs, AGENTS.md/CLAUDE.md, config with run/test commands, smoke check, initial commit). Also upgrades the kit with --upgrade. Use when starting a new project from a boilerplate or when the user says "wf-setup".
metadata:
  version: 1.1.0
  usage: "wf-setup <project-name> [PROJECT-CODE] [--upgrade]"
---

# wf-setup — Step 0: initialise the workflow in a cloned boilerplate

Run **inside the root of a cloned boilerplate** (D2: no boilerplate URL yet — the user clones it
first, then runs this). The kit to install is the `kit/` folder **next to this SKILL.md**
(resolve this skill's directory from your platform; it contains `kit/rules`, `kit/roles`,
`kit/templates`, `kit/checklists`, `kit/docs`, `kit/scripts`).

Arguments: `<project-name>` (required unless `--upgrade`), `[PROJECT-CODE]` (3–5 uppercase
letters; propose one from the name if missing), `--upgrade`.

## Procedure

### 1. Confirm location
- Show the current directory and what you detect (client/server folders, package manifests,
  existing `docs/`, `.git`, existing `AGENTS.md`). If it does not look like a project root, ask
  before writing anything.
- **Split layout** — the folder itself has no package manifest but contains exactly the two layer
  repos (e.g. `<name>-frontend/` and `<name>-backend/`, each with its own `.git` and manifest,
  from `scaffold.py --split`): treat this folder as the **workflow home**. Install the kit and
  docs here, set `paths.client` / `paths.server` in config to the two subfolder names, prefix
  every command in `commands.*` with `cd <subfolder> &&`, run the placeholder pass (step 4)
  inside both subrepos, and `git init -b main` this folder for the workflow docs — it stays
  local unless the user adds a remote; the layer repos' remotes are the user's to create and
  push (never push during setup).
- If `.wf/config.json` already exists and `--upgrade` was not given → stop and offer `--upgrade`.

### 2. Git (D5)
- No `.git` → `git init -b main`.
- If remote `origin` points at the boilerplate repository, ask: "Remove the boilerplate `origin`
  so this project is never pushed into the boilerplate repo? (recommended: yes — you will add your
  own remote later)". Never create or push to a remote yourself.
- Record the main branch name in config (`git.main_branch`).

### 3. Install the kit → `.wf/`
Copy `kit/rules`, `kit/roles`, `kit/templates`, `kit/checklists`, `kit/scripts`, `kit/README.md`,
`kit/MCP-SETUP.md`, `kit/VERSION` into `.wf/`. Create `.wf/config.json` from
`.wf/templates/config.tmpl.json` with `{{PROJECT_NAME}}` / `{{PROJECT_CODE}}` replaced.
Verify: `python .wf/scripts/wf.py --help` runs (Python ≥ 3.9 required; if missing, tell the user).

### 4. Replace boilerplate placeholders
Search the repo (excluding `.git`, `node_modules`, build output, `.wf/templates`) for `{{...}}`
placeholders. Replace `{{PROJECT_NAME}}`, `{{PROJECT_CODE}}` and obvious derived ones (package
names, DB name, container names). For any other placeholder (ports, domains, …) ask the user in one
batch (≤ 5 questions, each with a recommended value).

### 5. Docs structure
Create (never overwrite existing files):
```
docs/00-registers/   doc-register.md, code-register.md, decision-log.md   (from templates)
docs/01-methodology/ methodology.md (ALWAYS from kit/docs — it is owned by the plugin),
                     runbook.md, compare-approach.md, readiness-check.md   (keep boilerplate's; else kit starters)
docs/02-brainstorm/  README.md: "Drop raw inputs here: notes, sheets, diagrams, screenshots."
docs/03-product/     project-overview.md, frd.md, design-direction.md, automation-test-cases.md (from templates)
docs/04-tech-specs/  sad.md, nfrd.md, conventions/{fe,be,db,api,git}.md   (keep boilerplate's; else kit starters)
                     sdd.md (template), adr/
docs/specs/          (empty, .gitkeep)
docs/reviews/        (empty, .gitkeep)
```
If the boilerplate keeps fixed docs elsewhere, move nothing — record their real paths in
`doc-register.md` instead. Mark kit starters as `Status: Draft (starter — review)` in the register.
If `sad.md`/`nfrd.md`/`runbook.md` are starters, fill what you can detect (stack, versions,
commands) and list the rest as open items for the user.

### 6. Commands & quality config
Detect commands from the runbook, `package.json` scripts, `Makefile`, `pyproject.toml`,
`docker-compose.yml`, etc. Fill `.wf/config.json → commands` (install, run, format, format_file
with `{file}`, lint, lint_file, typecheck, test_unit, test_integration, test_e2e, coverage, build,
static_analysis, dependency_audit) and `paths` (client, server, e2e, test_globs). For a
single-layer project set the present layer's path to `.` and prune `test_globs` to that layer
(drop `client/**` for API-only, `server/**` for UI-only). Read the coverage
threshold and max review rounds from the NFRD into `quality` (D7). Show the table to the user and
confirm in one question.

### 7. Human-only setup steps (wizard)
Some setup only the human can do: create third-party accounts, reveal API keys, paste CI secrets,
provision a database. Collect these instead of interrogating the user:
- Read the repo first (`.env*`, README, docker-compose, `.github/workflows/*` — every
  `secrets.*`/`vars.*` reference is a value the wizard must produce), then list the ordered
  stages and the values each captures; confirm the list before writing anything.
- Generate a wizard script from `.wf/templates/wizard.tmpl.sh`: one `stage` per step in dependency
  order — open the URL, say exactly what to click and copy, capture the value (`ask_secret` for
  anything secret), write it where it belongs (`.env`, `gh secret`), `confirm` before any
  irreversible action. Never invent UI steps you cannot verify — check the docs or ask.
- `bash -n` the script (`shellcheck` if available), `chmod +x`. Do **not** run it end-to-end
  yourself: it opens browsers and blocks on human input; trace it statically instead.
- Wizards are ephemeral by default — save under `scripts/`, delete after the run; commit only if
  the user wants a repeatable setup path (then link it from the README).

### 8. Agent instructions (portable — CR4)
- `AGENTS.md` from `.wf/templates/agents-md.tmpl.md`. If the boilerplate already has one, keep its
  content and add the template's *How we work* and *Workflow commands* sections.
- `CLAUDE.md` = `@AGENTS.md` (template). Offer `GEMINI.md` with `@AGENTS.md` too.
- Fill the commands table from config.

### 9. Portability options — ask ONE question (multi-select, recommended defaults ✔)
1. ✔ Vendor the `wf-*` skills into the repo at `.agents/skills/` so every teammate and tool has
   the commands after cloning: `python .wf/scripts/wf.py vendor --source <dir containing this skill> --targets agents`.
   (Add `claude` only for teammates who will NOT install the Claude Code plugin — otherwise
   Claude Code would list the commands twice.)
2. ✔ Install the tool-agnostic git pre-commit hook: `python .wf/scripts/wf.py githooks install`.
3. ☐ Export native sub-agent files for other tools: `python .wf/scripts/wf.py agents --tool opencode|copilot`
   (Claude Code plugin users already have the agents).
4. ☐ Write MCP config for other tools — see `.wf/MCP-SETUP.md`.

### 10. .gitignore
Append if missing: `.wf/state/`, `*.md.lock`, `docs/03-product/implementation-tracker.xlsx`,
`e2e/.scratch/`.

### 11. Smoke check
Run `install`, then `python .wf/scripts/wf.py check` (lint, typecheck, unit, integration, build).
It must pass on the empty project. On failure: show the failing command + output tail, propose a
fix, and ask before changing boilerplate code. Then run `python .wf/scripts/wf.py doctor`.

### 12. Initial commit
`chore(wf): initialise dev-workflow kit for <project-name>` (nothing is pushed).

### 13. Close-Out
Follow `.wf/rules/close-out.md` (no WI). Next command: put raw inputs in `docs/02-brainstorm/`,
then run `wf-project-plan "<Project Name>"`.

## --upgrade
Overwrite `.wf/rules`, `.wf/roles`, `.wf/templates`, `.wf/checklists`, `.wf/scripts`,
`.wf/README.md`, `.wf/MCP-SETUP.md`, `.wf/VERSION` and `docs/01-methodology/methodology.md` from
the kit; merge new keys into `.wf/config.json` without changing existing values; re-vendor skills
if `.agents/skills/wf-*` exists. Never touch other docs. Show `kit_version` old → new, update the
doc-register row and commit `chore(wf): upgrade kit to <version>`.
