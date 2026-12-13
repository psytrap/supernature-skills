# 🧭 P14 — Define the Release Surface for `from-scratch-skills`

## Context

- **Problem:** `CONCEPT.md` settles `vX.Y` tags, a root `CHANGELOG.md` with migration steps for breaking (`X`) releases, and per-skill `AGENTS.md` trigger snippets collected into one managed block. None of these exist yet, and `from-scratch-sync` cannot read them until they do.
- **Scope:**
  - Create the `CHANGELOG.md` format, including a migration block for breaking releases.
  - Write a short release checklist: how to choose `X` vs `Y`, how to tag, and the rule that `main` stays in a working state.
  - Document an `AGENTS.md` trigger snippet convention and add the snippet to every installable skill that needs one.
- **Non-Goals:**
  - Do not cut a release or create a tag in this Plan.
  - Do not add `metadata.version` or any version field to `SKILL.md` (decision in `CONCEPT.md`).
  - Do not write `from-scratch-sync` (see `P15`).
- **Codebase Anchors:** `CONCEPT.md`, `docs/skill-review.md`, `skills/from-scratch-planning/SKILL.md` (existing "Minimal AGENTS.md Trigger" section), `skills/from-scratch-baseline/SKILL.md` (session-hygiene rules), `skills/from-scratch-sdlc/SKILL.md`, `README.md`.

## Technical Plan & Constraints

- **Changelog format:** one entry per release `vX.Y`, grouped by skill, with a **Migration** block listing the exact steps for `X` releases. Migration steps must be runnable one at a time, because the sync skill confirms each step with the user.
- **Release checklist location:** a section in `docs/skill-review.md` (keeps one review document) or a new `docs/releasing.md`.
- **Trigger snippet convention:** each skill that needs an always-on gate carries a clearly marked snippet in its `SKILL.md` (as `from-scratch-planning` does). The sync skill collects these into the managed `AGENTS.md` block. Skills that need no gate state that explicitly.
- **Constraint:** `SKILL.md` size targets from `docs/skill-review.md` (~30-60 lines) still apply, so snippets must stay short.
- **Open Design Decisions:**
  1. Release checklist in `docs/skill-review.md` vs. a new `docs/releasing.md`.
  2. Which of `from-scratch-sdlc` and `from-scratch-baseline` need a trigger snippet (`from-scratch-baseline` has session-hygiene rules that must be always-on).
  3. Exact marker text of the managed block, to be fixed here so the sync skill uses it.

## Implementation Checklist

1. Resolve the three open design decisions with the user.
2. Create `CHANGELOG.md` with the entry template and a migration-block example.
3. Write the release checklist (version rule, tagging, `main` stays working).
4. Add or confirm the trigger snippet in each installable skill, with a documented marker convention.
5. Doc-Sync `README.md`, `CONCEPT.md` and `docs/skill-review.md`, then commit implementation atomically.
6. Archive this Plan in `.planning/archive/<YYYY>-W<NN>/`, remove it from `.planning/README.md`, and commit separately.

## Verification & Doc-Sync

- `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` exits `0`.
- `grep -rnE 'metadata:|^version:' skills/*/SKILL.md || true` returns empty (no version fields in frontmatter).
- A manual read-through confirms every installable skill either has a trigger snippet or states that it needs none.
- Doc-Sync targets: `README.md`, `CONCEPT.md`, `docs/skill-review.md`.
