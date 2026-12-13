# 🧭 P12 — Dogfood: Reference `supernature-*` Skills via Thin Repo-Local Shims

## Context

- **Problem:** This repository develops the `supernature-*` skills under `skills/` but currently only dogfoods `supernature-planning` via a thin forwarding shim in `.agents/skills/supernature-planning/SKILL.md`. The other workflow skills (`supernature-baseline`, `supernature-sdlc`, `supernature-scope`) are not yet active as repo-local runtime skills.
- **Scope:** Dogfood the applicable `supernature-*` skills in this repository by creating thin Markdown forwarding shims under `.agents/skills/supernature-<name>/SKILL.md` for `supernature-baseline`, `supernature-sdlc`, and `supernature-scope` referencing `../../../skills/supernature-<name>/SKILL.md` directly (matching the existing `.agents/skills/supernature-planning/SKILL.md` pattern), plus an empty/no-op guard skill at `.agents/skills/supernature-sync/SKILL.md`, apply `supernature-baseline` to `AGENTS.md` (SSoT hierarchy, hard invariants, canonical commands, `<= 150` lines) and `supernature-sdlc` to `docs/` (all 5 aspects discoverable or explicit `N/A` + Security gap notice), and sync `README.md` accordingly.
- **Non-Goals:**
  - Do **not** use the `supernature-sync` vendoring workflow in this upstream repository (avoids duplicating `skills/` into `.agents/skills/` and avoids `VERSION` drift noise).
  - Do not symlink `skills/` into `.agents/skills/` (prohibited by `AGENTS.md` and `docs/skill-review.md` §4).
- **Codebase Anchors:** `AGENTS.md` (Product vs. Runtime Skills Boundary), `.agents/skills/supernature-planning/SKILL.md` (reference shim pattern), `skills/supernature-*/SKILL.md`, `README.md`, `docs/skill-review.md` (§4 symlink check).

## Technical Plan & Constraints

- **Settled Design Decisions:**
  1. **Thin Forwarding Shims (No Sync Workflow):** Create thin Markdown shims under `.agents/skills/supernature-<name>/SKILL.md` with matching frontmatter (`name` + `description`) that forward directly to `../../../skills/supernature-<name>/SKILL.md` as SSoT. Never vendor copies via `supernature-sync` and never use filesystem symlinks.
  2. **Skill Coverage & No-Op `supernature-sync` Shim:** Create thin forwarding shims for `supernature-baseline`, `supernature-sdlc`, and `supernature-scope` (alongside existing `supernature-planning`), and provide an empty/no-op guard skill at `.agents/skills/supernature-sync/SKILL.md` (valid YAML frontmatter + explicit notice that this repository is the upstream catalog so downstream sync does not apply here).
  3. **`AGENTS.md` & `docs/` Dogfooding Included:** Apply `supernature-baseline` to root `AGENTS.md` (keeping `<= 150` lines, linking to `docs/` instead of duplicating prose) and `supernature-sdlc` across `docs/` (ensuring all 5 aspects are discoverable via existing/new docs or explicit `N/A`, plus the explicit Security gap notice).
- **Open Design Decisions:** None.
- **Constraints:**
  - Every shim must stay minimal (frontmatter + 1–2 line forwarding link to `../../../skills/supernature-<name>/SKILL.md`), with zero duplicated skill rules.
  - `find .agents/skills -type l || true` must remain empty.

## Implementation Checklist

1. Create thin forwarding shims under `.agents/skills/supernature-{baseline,sdlc,scope}/SKILL.md` referencing `../../../skills/supernature-<name>/SKILL.md` (matching `.agents/skills/supernature-planning/SKILL.md`), and create the empty/no-op guard skill at `.agents/skills/supernature-sync/SKILL.md`.
2. Apply `supernature-baseline` to `AGENTS.md` (update Product vs. Runtime Skills Boundary exception list, add ordered SSoT hierarchy, hard invariants, and canonical commands while keeping `AGENTS.md <= 150` lines).
3. Apply `supernature-sdlc` to `docs/` (audit existing docs against all 5 aspects, confirm method choices with the user for any undefined aspects, record explicit `N/A` where applicable, and include the explicit Security gap notice).
4. Doc-Sync `README.md` (`.agents/skills/` and `docs/` descriptions).
5. Run all `docs/skill-review.md` §4 deterministic checks (`check_plan_index.py`, `unittest`, symlink check, leak grep, `.planning/` coupling grep).
6. Commit implementation + Doc-Sync atomically, then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `find .agents/skills -type l || true` returns empty (zero symlinks).
- Verify `.agents/skills/supernature-{planning,baseline,sdlc,scope}/SKILL.md` forward to `skills/supernature-<name>/SKILL.md` and `.agents/skills/supernature-sync/SKILL.md` exists as a valid no-op guard with matching frontmatter.
- `wc -l AGENTS.md` is `<= 150` lines and all 5 SDLC aspects + Security gap notice are discoverable under `docs/` (or linked from `README.md`).
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `AGENTS.md`, `README.md`, `docs/*.md`.
