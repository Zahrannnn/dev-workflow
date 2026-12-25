# Changelog

## Unreleased
- Round-2 skill injections from upstream sources (see ATTRIBUTION.md § Round 2): wayfinder fog-of-war
  planning (`wf-impl-plan` 4b + `--replan`), tdd seams + anti-patterns (`wf-wi-implement` Red, new
  `checklists/test-quality-checklist.md`), grill-with-docs WI-level clarify (`wf-wi-plan` 5),
  domain-modeling term discipline (`wf-project-plan` 2, `wf-wi-plan` 4), wizard scripts for
  human-only setup (`wf-setup` 7, vendored `templates/wizard.tmpl.sh`), impeccable
  refinement-preserves/brief-wins (`wf-wi-plan` 4a, `wf-wi-implement` Green), caveman voice
  (`rules/communication.md`, `wf-status`). Changed skills bumped to 1.1.0; skill count unchanged (14).
- ZCode plugin: `.zcode-plugin/plugin.json` (the same 14 skills, 8 sub-agents and 3 hooks), with
  `hooks/zcode-hooks.json` + `hooks/run-hook.cmd` so the hooks also run when ZCode starts them with
  cmd.exe on Windows, and `mcp/npx-launcher.cjs` so the MCP servers start without a shell.
- Claude Code hooks moved from `hooks/hooks.json` to `hooks/claude-hooks.json` (declared in
  `.claude-plugin/plugin.json`), because ZCode loads `hooks/hooks.json` automatically as well.

## 1.0.0 — 2026-12-16
First release, built from design spec v0.1 plus the review answers (D1–D8) and change requests (CR1–CR4).
- 14 skills (`wf-setup` … `wf-project-review`, `wf-status`, `wf-adr`, `wf-tracker`) in Agent Skills format.
- Portable project kit (`.wf/`): rules, 8 roles, 22 templates, 7 checklists, fixed-doc starters, methodology.
- `wf.py` helper: show, status, validate, trace, gate, check, next-id, set-status, task-status, sync,
  scaffold-spec, add-finding, update-finding, add-round, mission, tracker (xlsx), agents, vendor, githooks, doctor.
- Claude Code plugin: 8 sub-agents (`model: inherit`), hooks (fixed-doc guard, format/lint on edit,
  checks on Stop during implement/fix), Context7 + Playwright MCP.
- `install.py` for Codex, Cursor, Gemini CLI, Copilot, OpenCode and the shared `~/.agents/skills`.
