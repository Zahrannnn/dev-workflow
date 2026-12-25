---
name: start-project
description: Start a new freelance or company software project from a short brief using Zahrannnn's private Vite, Next.js, NestJS or .NET starters and dev-workflow. Use for greenfield stack selection and scaffolding, including "ابدأ مشروع جديد" and "اختار ستاك من الستارترز". For an existing boilerplate use wf-setup directly.
---

# Start project

Reply in the user's language. Extract name, short brief, target directory, team or hosting constraints and any explicit stack. Suggest a slug and a 3–5 uppercase letter code. Ask only for missing information that affects the choice.

## Choose together

Recommend one composition with a concrete reason tied to the brief. Give one alternative only if a real tradeoff exists. Respect company constraints and explicit preferences.

- Vite for browser-only SPAs, internal dashboards and static hosting. Next.js for public indexed pages, server rendering or integrated server routes.
- Existing API or UI-only work can skip a backend. Next.js alone can handle modest server needs. For independent APIs, mobile clients or workers, prefer NestJS for TypeScript teams or .NET for C# / EF Core ecosystems. Both API starters support PostgreSQL. Skip the UI for API-only briefs.
- Single-layer briefs are first-class: for an API-only project scaffold with only `--api` (no `--split`) — the starter lands at the destination root as one repository, which is also the workflow home. Same for a UI-only brief with only `--ui`. Never invent a placeholder layer for symmetry.
- Confirm the proposed stack and destination together unless already chosen or delegated. For advice-only requests stop here. Keep client data local and omit secrets.

## Materialize

Run the helper by absolute path relative to this skill. Supply only selected layers. Use a fresh directory or an empty one outside another repository. Git needs authenticated read access to Zahrannnn/starter-packages. On access failure check gh auth status and Git credential configuration. Never pass tokens in URLs or substitute public templates.

    python "<skill-dir>/scripts/scaffold.py" "<destination>" --ui vite --api nestjs

Choices are vite or next and nestjs or dotnet. Default ref is main. Use --ref with a branch or tag for a specific release. Report the resolved revision. When the frontend and backend deploy separately, add `--split`: the parent folder becomes the workflow home and `<name>-frontend/` plus `<name>-backend/` are written as two independent Git repos, each layer at its repo root, both pinned to the same starter commit.

Recommend one `--profile` for the selected layers and confirm it with the user.

- `lite` suits prototypes and small applications. Use native fetch for the UI and a modular API with PostgreSQL support and optional JWT authentication.
- `standard` suits mid-sized projects that need TanStack Query and Zod in the UI or configurable role permissions and optional auditing in the API.
- `full` is the CLI default and preserves the complete original starter. Choose it when the project needs the complete toolchain.

The frontend demo and backend example are independent. Plan their integration around the actual project endpoints.

Lite and standard never copy the whole starter; only profile files land in the output. Ask which profile the user wants when it is not stated; never silently downgrade a project from full. The helper prints the profile and resolved commit in its output, for example `Exported vite (profile=lite) at <sha> to <dest>` — quote both in the report. Profiles are data-only: exact file copies, no globs or templating; the helper rejects unsafe manifests (including absolute and Windows drive paths), escaping paths, symlinks and file/directory collisions before creating the destination. For offline or pinned testing of committed versions pass --source <local checkout> with --ref instead of the private URL. No generation code from the source is ever executed.

Inspect the resulting tree, README files and all applicable AGENTS.md instructions. Save the brief, constraints, stack rationale and open questions in docs/02-brainstorm/brief.md before the setup commit. Keep the private source URL out of client-facing docs.

## Continue through Step 0

Read and execute the sibling wf-setup/SKILL.md with the project name and code in the new root. If missing, obtain Zahrannnn/dev-workflow via Git in a temporary directory and use skills/wf-setup there. Follow its prompts, checks and commit rules. Use the new dev-workflow sequence even if legacy wf-init or wf-plan skills are installed.

- Single layer lives at repo root. For two separately deployed apps prefer `--split`: the parent folder is the workflow home (docs/, .wf/, a local workflow Git repo) and `<name>-frontend/` plus `<name>-backend/` are independent repos — create their GitHub remotes and push yourself when ready; never push during setup. For a classic pair use client/ and server/ in one repo, keep nested conventions and link both from root AGENTS.md. Scope commands to the right working directories, include both in checks, verify API URL, ports and CORS, and account for nested Husky and GitLab CI configs. Preserve existing CLAUDE.md instructions. Avoid blind namespace renames.
- Before the initial setup commit, use sibling project-memory to initialize docs/knowledge/handoff.md and its AGENTS.md pointer. Include the brief path and actual smoke-check results. Keep private pricing and sales notes out of the repository. If the optional skill is unavailable, report the skipped handoff and continue setup.
- Distinguish copied sources from a verified setup. If interrupted resume wf-setup in place. Never recreate over work. Do not publish new projects during setup.
- Report path, stack, checks and outstanding decisions. Next is wf-project-plan with the brief, then wf-impl-plan after project planning. Do not start feature implementation during bootstrap.
