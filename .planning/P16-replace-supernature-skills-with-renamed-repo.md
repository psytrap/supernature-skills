# 🧭 P16 — Replace Original `supernature-skills` & Rename Repository

## Context

- **Problem:** `from-scratch-skills` was built cleanly from scratch to supersede the original `supernature-skills` repository, but both repositories still coexist under the parent directory (`../supernature-skills` and `../from-scratch-skills`) and all repository docs, headers, and URLs still carry the `from-scratch-skills` name.
- **Scope:** Safely inspect and delete the original `../supernature-skills` directory, rename `../from-scratch-skills` to `../supernature-skills`, update repository references (`README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`, open Plans `P02`, `P11`, `P12`, and—if Decision 1 selects it—the `skills/` and `.agents/skills/` names and managed `AGENTS.md` markers).
- **Non-Goals:**
  - Do not delete `../supernature-skills` without pre-flight inspection (`git status`, unpushed branches/commits, `git remote -v`) and explicit human confirmation.
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `README.md`, `AGENTS.md`, `docs/skill-review.md` (note line 69 leak grep currently flags `supernature`), `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`, `skills/from-scratch-*/SKILL.md`, `.agents/skills/from-scratch-planning/SKILL.md`, `.planning/P02*`, `.planning/P11*`, `.planning/P12*`, `.planning/README.md`, and sibling host directory `../supernature-skills`.

## Technical Plan & Constraints

- **Pre-Flight Safety Gate (Destructive Action):** Before deleting `../supernature-skills`, inspect its `git status --short`, `git branch -a`, `git remote -v`, and `git log -n 5` outside the sandbox (host filesystem access is required for sibling directory `../supernature-skills`). Capture any `origin` remote URL if needed, and confirm deletion (or backup move) with the user.
- **In-Repo Updates Before Outer Directory Rename:** Perform all in-repo renames, documentation updates, `docs/skill-review.md` §4 leak-grep updates (removing `supernature` from the forbidden leak list), and verification checks *before* renaming the parent folder `../from-scratch-skills` -> `../supernature-skills`, because renaming the active workspace directory invalidates the active shell/IDE path.
- **Verification Invariants:** All `docs/skill-review.md` §4 checks (`check_plan_index.py`, offline `unittest` suite, symlink check, leak grep, non-`planning` `.planning/` coupling grep) must exit `0` after the rename.

### Open Design Decisions (Confirm Before Execution)

1. **Skill & Marker Prefix:** Rename skills and managed `AGENTS.md` markers from `from-scratch-*` -> `supernature-*` (`supernature-planning`, `supernature-sdlc`, `supernature-baseline`, `supernature-sync`, `<!-- supernature-skills:start/end -->`) OR rename only the repository directory/title/URL while keeping `from-scratch-*` skill names.
2. **Original `supernature-skills` Remote & Backup:** Permanently delete `../supernature-skills` (`rm -rf`) after pre-flight checks vs. move it to a temporary backup path first; confirm whether to attach its `origin` Git remote URL (if any) to the renamed repo.
3. **Default Branch (`master` -> `main`):** Currently this repo uses `master` while `README.md`, `docs/releasing.md`, and `from-scratch-sync` reference `main`. Confirm whether to rename `master` -> `main` as part of `P16`.
4. **Archival Timing:** Archive `P16` inside `from-scratch-skills` immediately before the outer `mv ../from-scratch-skills ../supernature-skills` (so the final host `mv` leaves a clean, already-archived repo ready to reopen at `../supernature-skills`), OR reopen the workspace at `../supernature-skills` and archive `P16` there.

## Implementation Checklist

1. Resolve Open Design Decisions 1–4 with the user.
2. Pre-flight inspect `../supernature-skills` (`git status`, `git remote -v`, branches, recent commits) and confirm deletion/backup + remote transfer with the user.
3. Update repository references (`README.md`, `AGENTS.md`, `docs/skill-review.md` §4 leak grep, `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`, open Plans `P02`, `P11`, `P12`, `.planning/README.md`) — and if Decision 1 selects `supernature-*`, `git mv` `skills/from-scratch-*` and `.agents/skills/from-scratch-planning` and update frontmatter/markers/references accordingly.
4. If Decision 3 selects `main`, rename local branch (`git branch -m master main`) and attach any confirmed `origin` remote URL.
5. Run all Section 4 deterministic checks and commit in-repo changes atomically.
6. Archive `.planning/P16-replace-supernature-skills-with-renamed-repo.md` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (timing per Decision 4).
7. With explicit user confirmation, delete (or back up) `../supernature-skills` and rename `../from-scratch-skills` -> `../supernature-skills`, then verify `git status --short` and `check_plan_index.py` in the renamed directory.

## Verification & Doc-Sync

- `python3 skills/<planning-skill>/scripts/check_plan_index.py --root .` exits `0`.
- `python3 -B -m unittest discover -s skills/<planning-skill>/tests -p 'test_*.py' -v` exits `0` (all tests pass).
- `docs/skill-review.md` §4 leak grep (updated for `supernature-skills`), non-`planning` `.planning/` coupling grep, frontmatter `metadata:`/`version:` grep, and `find .agents/skills -type l` all return empty.
- `test ! -e ../from-scratch-skills && test -d ../supernature-skills/.git` exits `0` after the outer rename.
- `git status --short` is empty.
- Doc-Sync targets: `README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`.
