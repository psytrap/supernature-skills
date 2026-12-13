# 🧭 P12 — Dogfood: Reference `supernature-*` Skills via Thin Repo-Local Shims

## Context

- **Problem:** This repository develops the `supernature-*` skills under `skills/` but currently only dogfoods `supernature-planning` via a thin forwarding shim in `.agents/skills/supernature-planning/SKILL.md`. The other workflow skills (`supernature-baseline`, `supernature-sdlc`, `supernature-scope`) are not yet active as repo-local runtime skills.
- **Scope:** Dogfood the applicable `supernature-*` skills in this repository by creating thin Markdown forwarding shims under `.agents/skills/supernature-<name>/SKILL.md` for `supernature-baseline`, `supernature-sdlc`, and `supernature-scope` referencing `../../../skills/supernature-<name>/SKILL.md` directly (matching the existing `.agents/skills/supernature-planning/SKILL.md` pattern), plus an empty/no-op guard skill at `.agents/skills/supernature-sync/SKILL.md`, and update `AGENTS.md` and `README.md` accordingly.
- **Non-Goals:**
  - Do **not** use the `supernature-sync` vendoring workflow in this upstream repository (avoids duplicating `skills/` into `.agents/skills/` and avoids `VERSION` drift noise).
  - Do not symlink `skills/` into `.agents/skills/` (prohibited by `AGENTS.md` and `docs/skill-review.md` §4).
- **Codebase Anchors:** `AGENTS.md` (Product vs. Runtime Skills Boundary), `.agents/skills/supernature-planning/SKILL.md` (reference shim pattern), `skills/supernature-*/SKILL.md`, `README.md`, `docs/skill-review.md` (§4 symlink check).

## Technical Plan & Constraints

- **Settled Design Decisions:**
  1. **Thin Forwarding Shims (No Sync Workflow):** Create thin Markdown shims under `.agents/skills/supernature-<name>/SKILL.md` with matching frontmatter (`name` + `description`) that forward directly to `../../../skills/supernature-<name>/SKILL.md` as SSoT. Never vendor copies via `supernature-sync` and never use filesystem symlinks.
  2. **Skill Coverage & No-Op `supernature-sync` Shim:** Create thin forwarding shims for `supernature-baseline`, `supernature-sdlc`, and `supernature-scope` (alongside existing `supernature-planning`), and provide an empty/no-op guard skill at `.agents/skills/supernature-sync/SKILL.md` (valid YAML frontmatter + explicit notice that this repository is the upstream catalog so downstream sync does not apply here).
- **Open Design Decisions:**
  1. **`AGENTS.md` Updates:** Confirm whether to also apply `supernature-baseline` / `supernature-sdlc` to this repo's `AGENTS.md` and `docs/` in this Plan or only wire up the `.agents/skills/` shims here.
- **Constraints:**
  - Every shim must stay minimal (frontmatter + 1–2 line forwarding link to `../../../skills/supernature-<name>/SKILL.md`), with zero duplicated skill rules.
  - `find .agents/skills -type l || true` must remain empty.

## Implementation Checklist

1. Resolve Open Design Decision 1 with the user (whether `AGENTS.md`/`docs/` adoption is included or deferred).
2. Create thin forwarding shims under `.agents/skills/supernature-{baseline,sdlc,scope}/SKILL.md` referencing `../../../skills/supernature-<name>/SKILL.md` (matching `.agents/skills/supernature-planning/SKILL.md`), and create the empty/no-op guard skill at `.agents/skills/supernature-sync/SKILL.md`.
3. Update `AGENTS.md` (Product vs. Runtime Skills Boundary exception list) and `README.md` (`.agents/skills/` description) to reflect all dogfooded shims.
4. Run all `docs/skill-review.md` §4 deterministic checks (`check_plan_index.py`, `unittest`, symlink check, leak grep, `.planning/` coupling grep).
5. Commit implementation + Doc-Sync atomically, then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `find .agents/skills -type l || true` returns empty (zero symlinks).
- Verify `.agents/skills/supernature-{planning,baseline,sdlc,scope}/SKILL.md` forward to `skills/supernature-<name>/SKILL.md` and `.agents/skills/supernature-sync/SKILL.md` exists as a valid no-op guard with matching frontmatter.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `AGENTS.md`, `README.md`.
