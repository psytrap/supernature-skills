# 🧭 P34 — Rework `supernature-sdlc` for Method Differentiation (Sub-Plan of `P27`)

## Context

- **Problem:** Initial evaluation (`P32`) identified three method-differentiation conflations in [skills/supernature-sdlc/SKILL.md](../skills/supernature-sdlc/SKILL.md):
  1. Frontmatter and body bundle `setting up` (Bootstrap), `auditing` (Compliance Audit), and `updating` (Maintenance) without separating how an Audit behaves vs. greenfield Bootstrap.
  2. Aspect 4 (`Testing & Code Review`) conflates deterministic **Verification** (automated test tiers), qualitative **Code Review** (peer/design judgment), and merge/compliance gates.
  3. The explicit Security gap (`security skill, policy, or review process`) omits distinguishing security **audit** / threat-modeling from code review.
- **Scope:** Rework `skills/supernature-sdlc/SKILL.md` (and mirror frontmatter in `.agents/skills/supernature-sdlc/SKILL.md`) against the harmonized 5-method taxonomy codified in `P33` (`docs/skill-review.md`) while keeping the skill compact (`~30–60` lines) and zero-coupled to `.planning/`. Coordinate with `P29` (staged gap remediation on audit).
- **Non-Goals:**
  - Do not add a 6th SDLC aspect or introduce `.planning/` coupling.
  - Do not modify other skills in this Plan.
- **Codebase Anchors:** `skills/supernature-sdlc/SKILL.md`, `.agents/skills/supernature-sdlc/SKILL.md`, `docs/skill-review.md` (updated by `P33`), `skills/supernature-sync/migration.md` (`## Unreleased`), `README.md`.

## Technical Plan & Constraints

- **Prerequisite:** Execute `P33` first so `docs/skill-review.md` is the SSoT for the 5-method taxonomy.
- **Target Refinements in `skills/supernature-sdlc/SKILL.md`:**
  1. **Bootstrap vs. Audit vs. Maintenance:** Clarify that **Audit** inspects existing repo docs against the 5 aspects + Security gap and reports pass/fail coverage gaps first (confirming remediation before editing), whereas **Bootstrap** sets up missing docs via human-in-the-loop method selection and **Maintenance** syncs affected aspect docs on change.
  2. **Aspect 4 (`Verification, Testing & Code Review` or refined `Testing & Code Review`):** Explicitly distinguish deterministic automated **Verification** (multi-tier test commands) from qualitative **Code Review** (design/readability/risk judgment) and explicit merge gates.
  3. **Security Gap Wording:** Distinguish security **audit** / threat-modeling / vulnerability processes from general code review.
- **Open Design Decisions:** None (exact wording confirmed against `P33` taxonomy).

## Implementation Checklist

1. Verify `P33` is completed and rework `skills/supernature-sdlc/SKILL.md` for crisp Bootstrap/Audit/Maintenance, Verification vs. Code Review, and Security audit differentiation (keeping `<= 60` lines).
2. Mirror any frontmatter `description` change in `.agents/skills/supernature-sdlc/SKILL.md`.
3. Doc-Sync `skills/supernature-sync/migration.md` (`## Unreleased`) and `README.md` / `docs/skill-review.md` if summaries change.
4. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
5. Archive `P34` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, sync `## 🗺️ Roadmap`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-sdlc/SKILL.md` remains compact (`~30–60` lines).
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-sdlc/SKILL.md`, `.agents/skills/supernature-sdlc/SKILL.md`, `skills/supernature-sync/migration.md`, `README.md` (if affected).
