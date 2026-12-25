# Changelog

## Unreleased
- Renamed every skill into one `wf-` family (ADR-0001): the 14 core skills keep their names; the
  client ring becomes `wf-freelance` (router), `wf-discovery`, `wf-intake`, `wf-estimate`,
  `wf-proposal`, `wf-change`, `wf-update`, `wf-uat`, `wf-release`, `wf-handover`, `wf-onboard`,
  `wf-context`, `wf-memory`, `wf-start`. Arabic triggers and descriptions unchanged. Re-install
  the plugin/skills and re-vendor projects; remove old bare-name skill folders from shared skill
  directories by hand.
- Split projects: `wf-start` now recommends `scaffold.py --split` for separately deployed
  apps — the parent folder becomes the workflow home (docs/, .wf/, local workflow Git) while
  `<name>-frontend/` and `<name>-backend/` are written as two independent Git repos, each layer
  at its repo root, both pinned to the same starter commit. `wf-setup` detects the split layout,
  points config `paths` at the subrepos, prefixes commands with `cd <subfolder> &&`, runs the
  placeholder pass inside both, and keeps the workflow repo local; layer remotes are the user's
  to create and push.
- New client skill `wf-intake`: MCQ intake at project start — numbered questions with
  lettered options in the customer's language (Arabic/English, WhatsApp-friendly replies like
  "1ب" accepted), covering product, users, must-haves, data, integrations, design, operations
  and constraints; answers become scope seeds (`INT-nn`), roles/integration/NFR/design seeds
  mapped to the next wf steps. Wired into the `wf-freelance` router and referenced from
  `wf-discovery`. 28 skills total.
- Client lifecycle adopted into the plugin: the 13 freelance skills from
  `Zahrannnn/starter-packages` (`wf-freelance` router, wf-discovery, wf-estimate,
  wf-proposal, wf-change, wf-update, wf-uat, wf-release, wf-handover,
  wf-onboard, wf-context, wf-memory, wf-start) now ship inside the plugin —
  27 skills total. They were already written against dev-workflow's commands and docs layout;
  names and Arabic triggers kept verbatim. `wf.py vendor` now vendors all skills into project
  clones (previously wf-* only) so teams get the whole lifecycle; plugin version → 1.1.0.
- Round-2 skill injections from upstream sources (see ATTRIBUTION.md § Round 2): wayfinder fog-of-war
  planning (`wf-impl-plan` 4b + `--replan`), tdd seams + anti-patterns (`wf-wi-implement` Red, new
  `checklists/test-quality-checklist.md`), grill-with-docs WI-level clarify (`wf-wi-plan` 5),
  domain-modeling term discipline (`wf-project-plan` 2, `wf-wi-plan` 4), wizard scripts for
  human-only setup (`wf-setup` 7, vendored `templates/wizard.tmpl.sh`), impeccable
  refinement-preserves/brief-wins (`wf-wi-plan` 4a, `wf-wi-implement` Green), caveman voice
  (`rules/communication.md`, `wf-status`). Changed skills bumped to 1.1.0.
- ZCode plugin: `.zcode-plugin/plugin.json` (the same skills, 8 sub-agents and 3 hooks), with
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
