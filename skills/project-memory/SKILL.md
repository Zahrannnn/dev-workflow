---
name: project-memory
description: Initialize or refresh repository-local Project Memory, save a session handoff or record reusable lessons. Use for احفظ سياق المشروع or سلّم الشغل للشات الجاي. For read-only recall use project-context.
---

# Project Memory

Use docs/knowledge/ inside the selected project. Read the live state as in sibling project-context first. Respect existing memory paths and human notes. Use the project's documentation language. Store only facts safe for the repository audience. Exclude credentials, customer records, commercial estimates, private conversations, personal paths and raw logs.

## Initialize or update

- Maintain one current handoff.md using the structure below. Replace only your own managed block between HTML comments project-memory:start and project-memory:end. Append that block once if absent. If markers conflict, preserve content and report the problem. Skip equivalent updates, including changes solely to a timestamp.
- Create lessons-learned.md only for repeatable, demonstrated lessons (symptom, cause, fix, regression check, evidence). Link existing conventions instead of duplicating them.
- Create known-issues.md only for unresolved issues outside the tracker (stable ID, effect, reproduction, owner if known, next check). Close resolved rows with evidence. Link tracked findings by ID.
- Create integrations.md only for actual services (purpose, owning code, environment variable names only, local substitute, health check). Update rows by service name.
- During initial adoption add one short Project Memory section to root AGENTS.md pointing to handoff.md and instructing agents to refresh it before workflow close-out when state changes. Keep existing instructions. For .wf projects register changed knowledge docs in docs/00-registers/doc-register.md with the correct version, status, date and owner. Respect existing register structure. Do not edit kit rules, set WI status, end missions or commit independently.

## Handoff contents

Include version, date, branch, observed baseline SHA before documentation edits or unborn state, active WI and goal, changes with paths, pending edits, last checks and outcomes, missing checks, blockers and one next command. Reference the canonical tracker, specs and ADRs. Keep actionable context short. Treat earlier test results as historical unless verified against this state. No invented owners, decisions or approvals.

Verify links, ensure one managed block and no duplicated register rows, inspect the scoped diff and report what changed. For a standalone save leave changes local. Never write information from one project into another.
