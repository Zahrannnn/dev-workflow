# Common WI Preamble (start of every WI skill)

Run these steps, in order, before the skill's own procedure.

1. **Kit check.** `.wf/config.json` must exist. If not → stop: "Run `wf-setup` first."
2. **Resolve the WI.** Accept `WI-03`, `03` or the full slug `WI-03-auth-login`.
   Run `python .wf/scripts/wf.py show <WI>`; it prints the WI block from
   `docs/03-product/implementation-plan.md` (goal, module, FRs, dependencies, status, tasks).
   Unknown WI → stop and list the closest matches.
3. **Entry status.** Compare the WI status with the skill's *Entry status* list.
   Wrong status → stop, say the current status and which command to run instead
   (see the table in `lifecycle.md`).
4. **Mission setup (model per role).** If the skill delegates to roles, follow
   `delegation.md` § Model selection: ask the user which model each role uses for this run
   (unless they already passed `--models`), and record it with
   `python .wf/scripts/wf.py mission start <skill> <WI-ID> --models "<role=model,...>"`.
   If the skill uses no roles, still run `mission start <skill> <WI-ID>`.
5. **Context pack.** Load `docs/specs/<WI-ID>/context.md` and **only** the documents it lists
   (`wf-wi-plan` creates this file, so it skips this step).
6. **Branch.**
   - `wf-wi-plan`: specs are planning artifacts and are committed on the main branch
     (`config.json → git.main_branch`). If the working tree is dirty on another branch,
     ask the user before switching.
   - All later WI skills: work on `wi/<WI-ID>` (create it from the main branch in
     `wf-wi-implement` if missing; other skills require it to exist).
   - If the project is not a git repository, skip branching and say so in the summary.
