# Conventions for agents running the workflow

## Running the workflow script
- The deterministic helper is `.wf/scripts/wf.py` (Python ≥ 3.9, standard library only;
  `openpyxl` is needed only for `tracker`).
- Call it as `python .wf/scripts/wf.py <command>`. If `python` is not Python 3 on this
  machine, use `python3` (or `py -3` on Windows). Always run from the project root.
- Prefer the script over hand-editing whenever it offers the operation
  (`set-status`, `task-status`, `sync`, `next-id`, `validate`, `trace`, `gate`).
  It keeps IDs, statuses and history consistent. Never edit status cells by hand.

## Asking the user
- Ask in batches of **at most 5** numbered questions, highest impact first.
- Every question carries your **recommended answer**; word it so "yes" accepts it.
- Use the platform's structured question tool if one exists; otherwise ask in chat and stop.
- Facts you can look up (files, code, docs, tool output) are your job — never ask the user for them.
- Decisions are the user's. Never silently assume a Must-level decision; record any assumption
  you make under "Open questions / assumptions" with an owner and a default.

## Writing files
- Always start a document from its template in `.wf/templates/`; keep every heading.
  Delete a section only if the template marks it `(optional)`; otherwise write `N/A — <reason>`.
- No unresolved placeholders (`{{...}}`, `TBD`, `TODO`) in a document you mark complete.
  `python .wf/scripts/wf.py gate ...` checks this.
- Paths in docs are repo-relative with forward slashes.
- Dates are ISO `YYYY-MM-DD`.

## Small working memory (P4)
- Never load the whole `docs/` tree. For WI skills, load `docs/specs/<WI-ID>/context.md`
  and only what it lists. Project-level skills load only the docs named in their procedure.

## Fixed documents
- Never edit `docs/01-methodology/*`, `docs/04-tech-specs/sad.md`, `docs/04-tech-specs/nfrd.md`
  or the rules part of `docs/04-tech-specs/conventions/*` without an accepted ADR. See `docs-policy.md`.

## Honesty
- Report test, lint and build results exactly as they came out. Never weaken, skip or delete
  a test to make it pass. Never mark a gate item checked unless you verified it.
