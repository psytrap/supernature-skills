# 🧭 P12 — Dogfood: Apply `from-scratch-skills` to This Repository

## Context

- **Problem:** This repository develops the `from-scratch-*` skills but only dogfoods `from-scratch-planning`, through a thin shim in `.agents/skills/from-scratch-planning/SKILL.md`. The planned install and update flow (`from-scratch-sync`, `VERSION` files, managed `AGENTS.md` block) is not exercised on the project itself, so `main` could break the sync without anyone noticing.
- **Scope (placeholder):** Apply the released skill set to this repository the same way a downstream project would, as the first real test of the sync flow.
- **Non-Goals:**
  - Do not start before the skills are renamed to `from-scratch-*` and `from-scratch-sync` exists.
  - Do not symlink `skills/` into `.agents/skills/` (project rule).
- **Codebase Anchors:** `AGENTS.md` (product vs. runtime boundary), `.agents/skills/from-scratch-planning/SKILL.md`, `CONCEPT.md`, `README.md`.

## Technical Plan & Constraints

- **Dummy Plan:** This is a stub. Details are filled in once the prerequisites exist.
- **Key tension:** Repository rule says `skills/` holds product artifacts and `.agents/skills/` holds repo-local runtime skills or shims. A real sync would vendor copies into `.agents/skills/from-scratch-*/`, which duplicates the product files. The Plan must decide how dogfooding fits that rule.
- **Open Design Decisions:**
  1. Vendor full copies (exercises the real flow, duplicates files) vs. keep thin shims (no duplication, tests less).
  2. Whether this repository installs from its own `main` (tests the bootstrap prompt) or from a separate checkout.
  3. How the managed `AGENTS.md` block coexists with the repository's own trigger lines.

## Implementation Checklist

1. Wait for the prerequisites: skills renamed to `from-scratch-*`, `from-scratch-sync` written, remote published.
2. Resolve the three open design decisions with the user and expand this Plan.
3. Run the bootstrap prompt from `README.md` in this repository and record what breaks.
4. Fix the findings in follow-up Plans.
5. Doc-Sync `AGENTS.md` and `README.md` if the boundary rule or install instructions change, or record `No documentation affected` with rationale.
6. Commit atomically, then archive this Plan and remove it from `.planning/README.md`.

## Verification & Doc-Sync

- `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` exits `0`.
- `find .agents/skills -type l || true` returns empty.
- `git status --short` is empty after the commits.
- Doc-Sync targets: `AGENTS.md`, `README.md`, `CONCEPT.md`.
