# 🧭 P16 — Replace Original `supernature-skills` & Rename Repository

## Context

- **Problem:** `from-scratch-skills` was built cleanly from scratch to supersede the original `supernature-skills` repository, but both repositories still coexist under the parent directory (`../supernature-skills` and `../from-scratch-skills`) and all repository skills, markers, docs, and headers still carry the `from-scratch-*` name.
- **Scope:** Safely inspect and rename the original `../supernature-skills` directory to `../supernature-skills-legacy` (backup instead of `rm -rf`), rename `../from-scratch-skills` to `../supernature-skills`, rename all skills, `.agents/skills/` shim, managed `AGENTS.md` markers, docs, and open Plans from `from-scratch-*` to `supernature-*`, and archive `P16` after reopening at `../supernature-skills`.
- **Non-Goals:**
  - Do not touch `../supernature-skills` without pre-flight Git inspection (`git status`, unpushed branches/commits, `git remote -v`) and explicit human confirmation.
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `README.md`, `AGENTS.md`, `docs/skill-review.md` (line 69 leak grep currently flags `supernature`), `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`, `skills/from-scratch-*/SKILL.md`, `.agents/skills/from-scratch-planning/SKILL.md`, `.planning/P02*`, `.planning/P11*`, `.planning/P12*`, `.planning/README.md`, and sibling host directory `../supernature-skills`.

## Technical Plan & Constraints

- **Settled Design Decisions:**
  1. **Skill & Marker Prefix (`supernature-*` everywhere):** Rename skills and managed markers from `from-scratch-*` -> `supernature-*` (`supernature-planning`, `supernature-sdlc`, `supernature-baseline`, `supernature-sync`, `.agents/skills/supernature-planning/`, `<!-- supernature-skills:start -->` / `<!-- supernature-skills:end -->`), update all docs and open Plans (`P02`, `P11`, `P12`, `.planning/README.md`), and update `docs/skill-review.md` §4 leak grep to remove `supernature` and guard against stale `from-scratch` leftovers.
  2. **Legacy Backup & Remote Transfer:** Rename `../supernature-skills` -> `../supernature-skills-legacy` after pre-flight Git inspection (never `rm -rf`), and confirm transferring any `origin` Git remote URL to this repository.
  3. **Archival Timing:** Archive `P16` **after** the outer directory rename (`../from-scratch-skills` -> `../supernature-skills`) and reopening the workspace at `../supernature-skills`.
  4. **Default Branch (`master` -> `main`):** Rename local branch `master` -> `main` via `git branch -m master main` to match GitHub's default branch, `README.md`, `docs/releasing.md`, and `supernature-sync`.
- **Open Design Decisions:** None (all 4 decisions locked).
- **Pre-Flight Safety Gate:** Inspect `../supernature-skills` (`git status --short`, `git branch -a`, `git remote -v`, `git log -n 5`) outside the sandbox before touching sibling host directories.
- **In-Repo Updates Before Outer Rename:** Complete all in-repo `git mv` renames, documentation updates, verification checks, and the implementation commit before renaming the parent folder `../from-scratch-skills` -> `../supernature-skills` (renaming the active folder invalidates the active shell/workspace path).

## Implementation Checklist

1. Pre-flight inspect `../supernature-skills` (`git status`, `git remote -v`, branches, recent commits) and confirm any `origin` remote transfer with the user.
2. Rename `skills/from-scratch-*` -> `skills/supernature-*` and `.agents/skills/from-scratch-planning` -> `.agents/skills/supernature-planning` via `git mv`, and update frontmatter `name:`, trigger snippets, and managed-block markers (`<!-- supernature-skills:start/end -->`).
3. Update all repository references (`README.md`, `AGENTS.md`, `docs/skill-review.md` §4 leak grep, `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`, open Plans `P02`, `P11`, `P12`, `.planning/README.md`).
4. Rename local branch `master` -> `main` (`git branch -m master main`) and attach any confirmed `origin` remote URL.
5. Run all Section 4 deterministic checks and commit in-repo changes atomically (`refactor(repo): rename repository and skills to supernature-* (P16)`).
6. With user confirmation, rename `../supernature-skills` -> `../supernature-skills-legacy` and `../from-scratch-skills` -> `../supernature-skills`.
7. Reopen workspace at `../supernature-skills`, verify `check_plan_index.py` + tests + `git status --short`, archive `.planning/P16-replace-supernature-skills-with-renamed-repo.md` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically (`docs(plans): archive P16 replace supernature-skills`).

## Verification & Doc-Sync

- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0`.
- `python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py' -v` exits `0` (all tests pass).
- `docs/skill-review.md` §4 leak grep (updated to flag stale `from-scratch` instead of `supernature`), non-`planning` `.planning/` coupling grep, frontmatter `metadata:`/`version:` grep, and `find .agents/skills -type l` all return empty.
- `test -d ../supernature-skills-legacy/.git && test -d ../supernature-skills/.git && test ! -e ../from-scratch-skills` exits `0` after the outer renames.
- `git status --short` is empty.
- Doc-Sync targets: `README.md`, `AGENTS.md`, `docs/skill-review.md`, `docs/releasing.md`, `CHANGELOG.md`, `CONCEPT.md`.
