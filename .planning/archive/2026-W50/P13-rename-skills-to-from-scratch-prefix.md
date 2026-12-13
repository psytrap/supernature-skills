# 🧭 P13 — Rename Skills to the `from-scratch-*` Convention

## Context

- **Problem:** `CONCEPT.md` settles the `from-scratch-*` prefix so skills stay unique in flat `.agents/skills/` folders (the Agent Skills layout allows no nesting or namespace prefix in `name`). The three existing skills still use bare names: `planning`, `agentic-sdlc`, `agentic-baseline`.
- **Scope:** Rename the three skills, their directories and their references. The new names are `from-scratch-planning`, `from-scratch-sdlc` and `from-scratch-baseline` (as listed in `CONCEPT.md`).
- **Non-Goals:**
  - Do not change skill behavior or wording beyond names and paths.
  - Do not create `from-scratch-sync` here (see `P15`).
  - Do not edit archived Plans under `.planning/archive/`.
- **Codebase Anchors:**
  - `skills/planning/`, `skills/agentic-sdlc/`, `skills/agentic-baseline/` (directories and `name:` frontmatter)
  - `.agents/skills/planning/SKILL.md` (forwarding shim) and its target path
  - `README.md`, `AGENTS.md`, `CONCEPT.md`, `docs/skill-review.md`
  - Open Plans that name the skills: `P02`, `P10`, `P11`, `P12`
  - `skills/planning/scripts/check_plan_index.py` and `skills/planning/tests/` (paths in docs and commands)

## Technical Plan & Constraints

- **Invariant:** each skill's `name:` frontmatter must equal its directory name (`docs/skill-review.md`, Frontmatter & Trigger).
- **Shim:** keep `.agents/skills/` free of symlinks. The shim directory is renamed to `.agents/skills/from-scratch-planning/` and still forwards by Markdown reference to `skills/from-scratch-planning/SKILL.md`.
- **Path updates:** every command and link that contains `skills/planning`, including `AGENTS.md`, the `README.md` verification block, and `docs/skill-review.md` checks, uses the new directory.
- **History:** use `git mv` so history follows the files.
- **Open Design Decisions:**
  1. Confirm the short names (`from-scratch-sdlc`, `from-scratch-baseline` drop the `agentic-` prefix).
  2. Whether `.planning/` and `check_plan_index.py` keep their current names (they are not skill names, so the default is yes).

## Implementation Checklist

1. Resolve the two open design decisions with the user.
2. `git mv` the three skill directories and the `.agents/skills/planning` shim directory.
3. Update `name:` frontmatter, shim `description`, and the relative forward link.
4. Update references in `README.md`, `AGENTS.md`, `CONCEPT.md`, `docs/skill-review.md`, and open Plans `P02`, `P10`, `P11`, `P12`.
5. Run all checks in Verification, then commit implementation atomically.
6. Archive this Plan in `.planning/archive/<YYYY>-W<NN>/`, remove it from `.planning/README.md`, and commit separately.

## Verification & Doc-Sync

- `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` exits `0`.
- `python3 -B -m unittest discover -s skills/from-scratch-planning/tests -p 'test_*.py'` passes.
- `grep -rnE 'agentic-sdlc|agentic-baseline|skills/planning|\.agents/skills/planning' . --exclude-dir=.git --exclude-dir=archive || true` returns only intentional historical mentions (for example in `CONCEPT.md` provenance), with each one justified.
- `find .agents/skills -type l || true` returns empty.
- Baseline-vs-Skill dry run (`docs/skill-review.md` §3) confirms `from-scratch-planning` still triggers from the `AGENTS.md` gate.
- Doc-Sync targets: `README.md`, `AGENTS.md`, `CONCEPT.md`, `docs/skill-review.md`.
