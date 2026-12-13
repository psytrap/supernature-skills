# 🧭 P15 — Create the `from-scratch-sync` Skill

## Context

- **Problem:** Downstream projects have no way to install, update or drop `from-scratch-*` skills. `CONCEPT.md` settles an agent-driven sync skill with no installer CLI, but the skill does not exist.
- **Scope:** Write `skills/from-scratch-sync/SKILL.md` covering the settled behavior in `CONCEPT.md`:
  - Ask the user which skills to use on every run; show the installed set (folders with a `VERSION` file); removals need confirmation.
  - Install into `.agents/skills/from-scratch-<name>/`, excluding `tests/`; write `VERSION` containing `X.Y-<short-hash>`.
  - Source is the `main` branch of the published repository ("latest on main").
  - Drift check with `diff -ru -x VERSION` against the commit named in `VERSION`; on drift, back up the files first, then offer merge or dump.
  - Maintain one managed block in the downstream `AGENTS.md` built from each installed skill's trigger snippet; confirm the diff before writing; never edit outside the markers.
  - Read `CHANGELOG.md` for `X` releases and run each migration step only after confirmation.
  - Update itself first and re-read its own `SKILL.md` before syncing other skills.
- **Non-Goals:**
  - No sync CLI or installer script.
  - No post-sync check or commit convention (see `P11`).
  - No per-project configuration (deferred in `CONCEPT.md`).
  - No offline or local-clone source in the first version.
- **Dependencies:** `P13` (names) and `P14` (`CHANGELOG.md` format, trigger snippets, marker text) must be done first.
- **Codebase Anchors:** `CONCEPT.md`, `docs/skill-review.md`, `README.md` (bootstrap prompt), `skills/` layout after `P13`.

## Technical Plan & Constraints

- **Skill review criteria:** the skill must pass the hard invariants in `docs/skill-review.md`: single-mode trigger, no hard cross-skill dependency, no harness-specific tool names, intentional gaps stated, human gates for destructive steps.
- **Tooling:** standard OS tools only (`git`, `diff`, `cp`), no bundled scripts, which keeps it an instruction-only skill.
- **Size:** keep to the soft target in `docs/skill-review.md`, with long procedures kept short or moved to `references/` if needed.
- **Open Design Decisions:**
  1. Backup location (default: a temp directory outside the skill folder, path reported to the user).
  2. How the skill treats an installed folder with no `VERSION` file (default: treat it as drifted).
  3. Bootstrap behavior when no `from-scratch-sync` is installed yet: the README prompt installs it first, then continues with the selection prompt.

## Implementation Checklist

1. Confirm `P13` and `P14` are archived, then resolve the three open design decisions with the user.
2. Write `skills/from-scratch-sync/SKILL.md` covering the behaviors listed in Scope.
3. Add a README row for the skill and update the bootstrap prompt placeholder once the remote exists.
4. Run the Baseline-vs-Skill dry run (`docs/skill-review.md` §3) against a throwaway repository: one fresh install, one update with a drifted file, and one near-miss prompt that should not trigger the skill.
5. Run the deterministic checks from `docs/skill-review.md` §4, then commit implementation atomically.
6. Archive this Plan in `.planning/archive/<YYYY>-W<NN>/`, remove it from `.planning/README.md`, and commit separately.

## Verification & Doc-Sync

- `wc -lw skills/from-scratch-sync/SKILL.md` stays within the soft size target.
- `grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/from-scratch-sync || true` returns empty.
- `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` exits `0`.
- Dry-run results (fresh install, drift update, near-miss) are reported to chat.
- Doc-Sync targets: `README.md` (skills table and bootstrap prompt), `CONCEPT.md`, `docs/skill-review.md` (boundary map entry for the new skill).
