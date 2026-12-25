---
name: project-onboard
description: Assess or adopt dev-workflow in an existing brownfield repository. Use for project onboarding, ضيف المشروع الحالي للورك فلو or استلام مشروع قديم. For new products use start-project. For orientation only use project-context.
---

# Project Onboard

## Assess first

Use sibling project-context. Determine repository boundaries, packages, runtime versions, package managers, CI, hooks, tests, docs, API contracts, migrations, branch policy and local changes. Distinguish discovered commands from verified results. Inspect scripts before running safe local checks. Do not run deployment, production migrations or installers during assessment. Record existing failures separately.

If the request is assessment-only, return a gap table (evidence, impact, action) and stop. If .wf/config.json exists, check kit version, doctor and validation when trusted. Preserve it, report missing pieces and offer targeted repair. Never reinitialize, silently upgrade or run legacy wf-init. For partial .wf state inventory conflicts before resuming.

## Adopt when requested

Use the installed sibling wf-setup/SKILL.md and its kit as the source of truth for structure, commands, confirmation, verification and close-out. Adapt Step 0 for a live repository:
- Keep real remotes, history, branches, package names, namespaces, existing docs and environment settings. Never apply boilerplate placeholder substitutions to application code. Do not copy a starter over the product.
- Present a concise mapping of detected package paths and checks plus any collisions. Resolve only actual conflicts with the user. Preserve local edits and staged files. Avoid overwriting hooks or existing agent instructions. Merge compatible sections once. Preserve existing CI and branch protections. Treat hook installation, vendoring and MCP configuration as setup choices.
- Register existing docs in place. Keep the current architecture and historical behavior separate from requested changes. Mark inferred requirements and gaps as draft. Do not fabricate completed work items, test results or approval history.
- Configure real commands per package. Initialize project-memory with the baseline and outstanding risks before close-out. Use the kit's checks and compare with baseline. Report blockers without fixing unrelated application defects. Commit only scoped setup files when the workflow calls for it and unrelated changes can be isolated. Never push.
- Verify rerunning assessment would recognize the initialized project. Report a path-level change summary, checks, unresolved decisions and the next applicable workflow step.
