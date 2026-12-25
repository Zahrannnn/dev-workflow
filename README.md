# dev-workflow — spec-driven + test-driven AI development workflow

A complete, reusable workflow for building software with AI coding agents:
**plan the project → plan the work → spec each Work Item → implement test-first → review in fresh
contexts → fix/rejudge loop → human approval → finalize**, with a single Markdown tracker, full
traceability, and no dependency on external skills (only optional MCP servers).

It ships as a plugin for **Claude Code** and **ZCode**, *and* as plain **Agent Skills** + a project kit,
so it works with any AI coding tool and can be shared with a team (CR4).

## Workflow diagrams

[Download the editable draw.io file](docs/diagrams/dev-workflow.drawio?raw=true) · [Jump to commands](#commands)

### Project lifecycle

![From setup and planning through work items to the release review. A NO-GO sends corrective work back through the cycle.](docs/diagrams/project-lifecycle.png)

### Work item cycle

![Each work item moves from specification and test-first implementation to independent review and human approval. Requested changes return for fixes and a fresh review before merge.](docs/diagrams/work-item-cycle.png)

## Commands
| Step | Command | Output | Status after |
|---|---|---|---|
| 0 | `wf-setup <name> [CODE]` | Workflow initialised inside the **cloned boilerplate** | — |
| 1 | `wf-project-plan "<Name>"` | Overview, FRD, SDD, Design Direction | — |
| 2 | `wf-impl-plan [--replan]` | `implementation-plan.md` (plan + tracker) | WIs `Planned` |
| 3 | `wf-wi-plan <WI>` | `docs/specs/<WI>/` context, PRD, tasks, test cases; DoR | `Specified` |
| 4 | `wf-wi-implement <WI>` | Code + tests (TDD) on `wi/<WI>`; dependency gate | `Implemented` |
| 5 | `wf-wi-review <WI>` | `findings.md` (8 dimensions, Source = Review) | `Verified` / `Changes Requested` |
| 6 | `wf-wi-fix <WI> [--include-minor]` | Fixes per finding | `Fixed` |
| 7 | `wf-wi-rejudge <WI>` | Same `findings.md` (Source = Rejudge-N) | `Verified` / `Changes Requested` / `Blocked` |
| 8 | `wf-wi-human-review <WI>` | `human-review.md` + your verdict | `Human Approved` |
| 9 | `wf-wi-finalize <WI>` | DoD, docs, lessons, **direct merge** | `Done` |
| 10 | `wf-project-review [--scope]` | Release audit → Go / No-Go | — |
| – | `wf-status` · `wf-adr "<title>"` · `wf-tracker` | Status · decision record · xlsx on demand | — |

## The client lifecycle around it

For freelance and client work, a second ring of 14 skills wraps the technical core — `freelance`
routes by intent, and every commercial hand-off stays sanitized: client-facing drafts in chat,
commercial terms and private notes never enter the product repo.

| Stage | Skill | Gives you |
|---|---|---|
| First contact | `client-discovery` | Scope brief with IDs, exclusions, open decisions — client recap + sanitized technical brief |
| Structured intake | `client-intake` | Lettered MCQ rounds in the customer's language; answers become scope seeds mapped to the wf steps |
| Sizing | `project-estimate` | Low/likely/high effort + timeline ranges with assumptions; internal only |
| Offer | `client-proposal` | Client-language proposal/SOW draft; never converts internal cost into a quote |
| Kick-off | `start-project` → `wf-setup` | Scaffold from a starter catalog, then initialise the workflow |
| Brownfield | `project-onboard` | Assess first, adopt `wf-setup` without overwriting a live repo |
| During build | `client-update` | Copy-ready weekly/milestone report; distinguishes merged ≠ deployed ≠ accepted |
| Scope change | `change-request` | Defect vs addition; authorized changes flow into `wf-impl-plan --replan` |
| Acceptance | `client-uat` | Client-language UAT pack + sign-off sheet; distinct from `wf-wi-human-review` |
| Release | `release-prepare` | Notes, rollout and rollback draft — requires a full GO from `wf-project-review` |
| Delivery | `project-handover` | Client pack (user guide, ops guide, receipt form) + private reconciliation |
| Any session | `project-context` / `project-memory` | Read-only orientation / verified handoff + lessons in `docs/knowledge/` |

**How to install, use and share it: [USAGE.md](USAGE.md).**

Full methodology: [`skills/wf-setup/kit/docs/methodology.md`](skills/wf-setup/kit/docs/methodology.md)
(copied into every project as `docs/01-methodology/methodology.md`).

## Install

### Claude Code (recommended: plugin — skills + 8 sub-agents + hooks + MCP config)
```
/plugin marketplace add "C:\path\to\dev-workflow"        # or <org>/<repo> once it is on GitHub
/plugin install dev-workflow@sw-factory
```
Commands appear as `/dev-workflow:wf-setup` etc. (you can also just say "run wf-wi-plan WI-03").

### ZCode (plugin — the same skills, sub-agents, hooks and MCP servers)
Settings → Plugin Management → Discover → **+** → add the `dev-workflow` folder (or `<org>/<repo>`) as a
marketplace → **Get** `dev-workflow`. Skills appear as `dev-workflow:wf-setup` etc.

### Any other tool (Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, …)
```
python install.py --list                 # show targets
python install.py --tool agents          # ~/.agents/skills (read by several tools)
python install.py --tool codex --tool cursor
python install.py --dest <skills dir>    # any tool not listed
```
Sub-agents for other tools are generated inside a project with
`python .wf/scripts/wf.py agents --tool opencode|copilot|claude`. MCP setup per tool:
[`kit/MCP-SETUP.md`](skills/wf-setup/kit/MCP-SETUP.md). Tool folder locations change over time —
check your tool's docs and use `--dest` if needed.

### Team sharing (no install needed per person)
`wf-setup` copies the kit into the project as **`.wf/`** (rules, roles, templates, checklists,
`wf.py`) and can vendor the skills into **`.agents/skills/`**. Commit both: anyone who clones the
repo — with any tool — has the full workflow, and `AGENTS.md` tells their agent how to use it.

## Quick start
1. Clone your boilerplate → open it in your AI tool → `wf-setup "My App" MYAPP`.
2. Drop notes/sheets/screenshots in `docs/02-brainstorm/` → `wf-project-plan "My App"`.
3. `wf-impl-plan` → approve the WI list.
4. Per WI: `wf-wi-plan` → `wf-wi-implement` → *(new session)* `wf-wi-review` → `wf-wi-fix` ⇄
   `wf-wi-rejudge` → `wf-wi-human-review` → `wf-wi-finalize`. `wf-status` tells you what's next.
5. Before release: `wf-project-review`.

Requirements: Git, Python ≥ 3.9 (standard library; `openpyxl` only for `wf-tracker`), Node.js for
the optional Context7/Playwright MCP servers.

## Decisions and change requests applied (from the design review)
| # | Decision | Where it lives |
|---|---|---|
| D1 | Claude Code primary; AGENTS.md keeps it portable | plugin + `agents-md.tmpl.md` |
| D2 | No boilerplate URL in v1: run `wf-setup` **inside a cloned boilerplate** | `skills/wf-setup` |
| D3 | External skills distilled (not called at runtime) | roles, checklists, skills — see ATTRIBUTION.md |
| D4 | One Markdown plan; xlsx generated **only on demand** (`wf-tracker`); no auto-regeneration hook | `wf.py tracker` |
| D5 | Git-repo-ready folder; no remote created | this repo; `wf-setup` offers to drop the boilerplate `origin` |
| D6 | **Direct merge** of `wi/<WI>` into main at finalize (squash by default) | `wf-wi-finalize`, `config.json → git` |
| D7 | Coverage & perf budgets from the NFRD | `nfrd.md` → `config.json → quality` |
| D8 | **You pick the model per role before each mission**; agents use `model: inherit` | `rules/delegation.md`, `wf.py mission --models` |
| CR1 | DoR no longer requires dependencies Done — spec ahead; dependency gate at implement start | `rules/lifecycle.md`, `wf.py set-status` |
| CR2 | Specs folder is `docs/specs/<WI>/` (no number prefix); project reviews in `docs/reviews/` | everywhere |
| CR3 | **One `findings.md` per WI** for review + every rejudge + human, with a **Source** flag (`Review`, `Rejudge-1`, `Rejudge-2`, `Human`) | `rules/findings.md`, `wf.py add-finding/update-finding/add-round` |
| CR4 | Works with any agent/tool and is shareable | Agent Skills format, `.wf/` kit in repo, `install.py`, `wf.py agents/vendor/githooks`, MCP-SETUP |

## Repository layout
```
.zcode-plugin/        plugin.json for ZCode
.claude-plugin/       plugin.json, marketplace.json for Claude Code
skills/wf-*/SKILL.md  14 commands (open Agent Skills format)
skills/wf-setup/kit/  the project kit → copied to <project>/.wf/
   rules/ roles/ templates/ checklists/ docs/ (fixed-doc starters + methodology) scripts/wf.py
agents/               sub-agents for Claude Code and ZCode (thin wrappers over .wf/roles — single source of truth)
hooks/                fixed-doc guard, format/lint on edit, checks on Stop: claude-hooks.json, zcode-hooks.json
.mcp.json             Context7 + Playwright for Claude Code
mcp/                  npx launcher for the MCP servers in ZCode
install.py            installer for other tools
tests/                unittest suite (static lint, script, template and hook tests)
```

## Testing the plugin
```
python -m unittest discover -s tests -v
```
Covers design §15 T1 (manifests, frontmatter, references), T2 (plan validation: valid, cycle, forward
dependency, missing FR, duplicate IDs; transitions; findings flow; IDs; mission; tracker; agents;
vendoring), T3 (template scaffolding, DoR gate, code traceability) and the hooks. T4–T6 (end-to-end
dry run on a sample project, injected-bug loop test, any-agent test) are manual runs — see
`methodology.md`.

## Versioning
Semver. The kit version is recorded in each project's `.wf/config.json` (`kit_version`); upgrade a
project with `wf-setup --upgrade`.
