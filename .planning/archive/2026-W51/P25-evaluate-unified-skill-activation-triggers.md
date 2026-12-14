# 🔗 P25 — Evaluate Unified `AGENTS.md` Activation Triggers for All `supernature-*` Skills

## Context

- **Problem:** Currently only `supernature-planning` defines an always-on `AGENTS.md` trigger snippet (2 lines), while `supernature-sdlc`, `supernature-baseline` (bootstrap/audit mode), `supernature-setup`, and `supernature-scope` rely purely on frontmatter `description` discovery (`None required`). In harnesses where frontmatter discovery is inconsistent or users want explicit always-on routing for all installed `supernature-*` skills, skills may fail to activate reliably.
- **Scope:** Evaluate and specify an activation-trigger contract for all five `supernature-*` skills inside the managed `AGENTS.md` block (`<!-- supernature-skills:start -->` ... `<!-- supernature-skills:end -->`) maintained by `supernature-setup`, balancing activation reliability against `AGENTS.md` token budget (`<= 150` lines) and false-positive risk.
- **Non-Goals:**
  - Do not duplicate full `SKILL.md` rules into `AGENTS.md` (triggers must remain ultra-compact 1-line routing gates).
  - Do not hardcode harness-specific slash commands or tool names.
  - Do not break `supernature-setup`'s managed-block ownership rules (never edit outside markers).
- **Codebase Anchors:** `docs/releasing.md` (§Managed `AGENTS.md` Trigger Block), `skills/supernature-setup/SKILL.md` (Step 7), `skills/supernature-planning/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-baseline/SKILL.md`, `skills/supernature-scope/SKILL.md`, `docs/skill-review.md` (§2 Frontmatter & Trigger).

## Technical Plan & Constraints

- **Key Trade-Off:** Always-on 1-line triggers in `AGENTS.md` improve recall across harnesses that weakly index `.agents/skills/*/SKILL.md` frontmatter, but overly broad triggers increase false-positive activations (testable via `P22`) and consume root `AGENTS.md` token budget.
- **Constraints:**
  - Total managed block for all 5 skills must stay compact (`~8–15` lines max) so root `AGENTS.md` remains well under `150` lines (`supernature-baseline` §1).
  - Each skill remains the SSoT for its own `## 🔗 AGENTS.md Trigger` snippet; `supernature-setup` Step 7 collects snippets strictly for **installed** skills.
  - Adding/changing trigger lines for existing skills is a managed-block contract change (`migration.md` notes if downstream action beyond `supernature-setup` Step 7 is needed).
- **Open Design Decisions:**
  1. **Trigger Format:** Compact 1-line bullet per installed skill (e.g., `- Before framing goals or decomposing initiatives -> invoke supernature-scope.`) vs. a compact `Skill | When to Invoke` routing table inside the managed block.
  2. **Scope of Skills Included:** Include all 5 skills (including `supernature-setup` itself) vs. the 4 workflow skills (`scope`, `sdlc`, `baseline`, `planning`) only.
  3. **Opt-In vs. Default:** Emit all installed skill triggers by default via `supernature-setup` Step 7 vs. keep non-planning triggers opt-in during `supernature-setup` confirmation.

## Implementation Checklist

1. Resolve Open Design Decisions 1–3 with the user.
2. Update `## 🔗 AGENTS.md Trigger` sections in all selected `skills/*/SKILL.md` files with crisp, non-overlapping 1-line trigger rules.
3. Verify `skills/supernature-setup/SKILL.md` Step 7 and `docs/releasing.md` §Managed `AGENTS.md` Trigger Block accurately describe collecting the unified trigger snippets.
4. Doc-Sync `README.md`, `docs/skill-review.md`, and `skills/supernature-setup/migration.md` (`## Unreleased`).
5. Run all `docs/skill-review.md` §4 checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and validate trigger precision via `P22` near-miss prompts.
6. Commit implementation + Doc-Sync atomically, then archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- Every skill in `skills/*/SKILL.md` has a consistent `## 🔗 (Minimal )?AGENTS.md Trigger` section matching the chosen format.
- Combined managed `AGENTS.md` block across all installed skills stays compact (`<= 15` lines).
- All `docs/skill-review.md` §4 deterministic checks pass and `git status --short` is empty.
- Doc-Sync targets: `skills/*/SKILL.md`, `docs/releasing.md`, `docs/skill-review.md`, `skills/supernature-setup/migration.md`, `README.md`.
