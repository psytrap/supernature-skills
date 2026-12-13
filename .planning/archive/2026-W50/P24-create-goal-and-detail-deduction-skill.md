# 🔭 P24 — Create Generic Goal-Framing & Detail-Deduction Skill

## Context

- **Problem:** The current `supernature-*` catalog (`supernature-baseline`, `supernature-sdlc`, `supernature-planning`, `supernature-sync`) starts after requirements are already concrete. There is no domain-agnostic upstream skill for capturing an abstract goal or vision and systematically deducing concrete details (scenarios, vertical slices, acceptance criteria, edge cases, and unresolved decisions) before technical documentation or execution planning begins.
- **Scope:** Create a single compact, domain-agnostic on-demand skill under `skills/supernature-<name>/SKILL.md` covering two connected zoom levels:
  1. **Abstract Goal Capture (Inception / Pivot):** Compact framing of desired outcome, target audience/context, hard constraints, explicit **non-goals**, key assumptions, and success signals — applicable to any project type (apps, CLIs, libraries, internal tools, or non-commercial projects; zero PM/corporate jargon).
  2. **Deductive Detail Decomposition (Repeatable per Goal / Initiative):** Read existing goal framing as SSoT (checking alignment against non-goals), deduce required behaviors/scenarios, slice into ordered, observable vertical increments with explicit cut-lines, and surface concrete acceptance criteria, edge cases, and unresolved decisions via a human gate before handing off.
- **Non-Goals:**
  - Do not tie the skill to commercial product-management ceremony (no PRDs, market analysis, personas, or story points).
  - Do not prescribe technical architecture, coding conventions, or test tooling (owned by `supernature-sdlc`).
  - Do not couple to `.planning/` or create implementation plans (owned by `supernature-planning`).
  - Do not add dedicated per-project skill config files (convention over config).
  - Do not hardcode one rigid framing or decomposition methodology (methods are selected per project when applying the skill).
- **Codebase Anchors:** `README.md` (`## 🧩 Skills`), `docs/skill-review.md` (§1 Boundary Map, §2 Quality Criteria, §3 Dry Run, §4 Deterministic Checks), `skills/supernature-sdlc/SKILL.md` (Aspect 1 `Specification` boundary), `skills/supernature-planning/SKILL.md` (`.planning/` boundary), `skills/supernature-sync/migration.md` (`## Unreleased`).

## Technical Plan & Constraints

- **Convention-Over-Config Entry Routing:**
  - If no goal/vision artifact exists (or the user asks to frame/revisit the overarching goal) -> run **Stage 1: Abstract Goal Capture** first, confirm with the user, then proceed to Stage 2.
  - If a goal artifact already exists (and the user brings a new capability/initiative) -> read it as SSoT, check against stated non-goals, and go straight to **Stage 2: Detail Deduction**.
- **Human-in-the-Loop Method Selection (Mirroring `supernature-sdlc`):**
  - When applying the skill, inspect existing repository artifacts/practices first, present concise method options with trade-offs suited to the project domain (e.g., goal brief / JTBD / problem-outcome statement for Stage 1; vertical slices / user flows / story mapping / contract examples for Stage 2), and confirm the chosen method(s) with the user before writing.
- **Hard Invariants (`docs/skill-review.md` §2):**
  - Compact `SKILL.md` (`~30–60` lines), valid YAML frontmatter (`name` matches folder, clear single-mode `Use when ...` trigger), zero `.planning/` coupling, zero personal/repo/harness leaks, human-in-the-loop decisions, and explicit `## 🔗 AGENTS.md Trigger` section.
- **Open Design Decisions:**
  1. **Skill Name:** Lock final `supernature-*` name for this domain-agnostic skill (candidates: `supernature-scope`, `supernature-concept`, `supernature-shaping`, `supernature-brief`, or `supernature-framing`).
  2. **Suggested Artifact Path:** Suggest a lightweight default path when none exists (e.g., `CONCEPT.md` or `docs/concept.md` or `docs/scope.md`), while accepting any existing repo file as SSoT.
  3. **`AGENTS.md` Trigger Disposition:** Confirm `None required` (activates on demand via frontmatter `description`, matching `supernature-sdlc`).

## Implementation Checklist

1. Resolve Open Design Decisions 1–3 with the user (skill name, suggested artifact path, trigger disposition).
2. Author `skills/<chosen-name>/SKILL.md` covering human-in-the-loop method selection, Stage 1 (Abstract Goal Capture), Stage 2 (Deductive Detail Decomposition), explicit handoff boundaries (no technical architecture or `.planning/` coupling), and `## 🔗 AGENTS.md Trigger`.
3. Run a Baseline-vs-Skill dry run per `docs/skill-review.md` §3 (including near-miss checks against `supernature-sdlc` and `supernature-planning`) and prune any redundant rules.
4. Doc-Sync `README.md` (`## 🧩 Skills` table), `docs/skill-review.md` (§1 Skill Boundary & SSoT Ownership map), and `skills/supernature-sync/migration.md` (`## Unreleased`).
5. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
6. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/<chosen-name>/SKILL.md` is compact (`~30–60` lines).
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `grep -rnE '^(version|metadata):' skills/*/SKILL.md || true` returns empty.
- `grep -rnE '^## 🔗 (Minimal )?AGENTS\.md Trigger' skills/<chosen-name>/SKILL.md` matches.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `README.md`, `docs/skill-review.md`, `skills/supernature-sync/migration.md`.
