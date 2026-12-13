# 🧭 P26 — Curate Established Outcome-Definition & Detail-Deduction Methods in `supernature-scope`

## Context

- **Problem:** [skills/supernature-scope/SKILL.md](../skills/supernature-scope/SKILL.md) currently mandates human-in-the-loop method selection but only names a few bare examples (`Compact Goal Brief`, `Jobs-to-be-Done`, `Story Mapping`, etc.) without selection criteria, domain fit, or trade-offs. Without a curated method guide, agents either fall back to generic prose or suggest ill-fitting frameworks for the project type.
- **Scope:** Curate a concise, domain-matched set of established methods and strategies for both stages of `supernature-scope` — **Stage 1 (Defining Desired Outcome & Boundaries)** and **Stage 2 (Deducing Concrete Details & Vertical Slices)** — with clear "best for" criteria and trade-offs so the agent recommends `2–3` tailored options during human-in-the-loop selection.
- **Non-Goals:**
  - Do not make any single method mandatory (method selection remains human-in-the-loop per project).
  - Do not bloat `skills/supernature-scope/SKILL.md` past `docs/skill-review.md` §2 soft size targets (`~30–60` lines) or introduce heavyweight PM templates.
  - Do not cross into technical architecture/testing (`supernature-sdlc`) or `.planning/` execution plans (`supernature-planning`).
- **Codebase Anchors:** `skills/supernature-scope/SKILL.md` (lines 20–32), `docs/skill-review.md` (§2 Token Economy & §4 Deterministic Checks), `skills/supernature-sync/SKILL.md` (vendors full skill folder excluding `tests/`), `skills/supernature-sync/migration.md` (`## Unreleased`).

## Technical Plan & Constraints

- **Candidate Curated Method Catalog (With Domain Fit):**
  - **Stage 1 — Defining Desired Outcome & Boundaries:**
    1. **Problem-Outcome Brief** — Small tools, CLIs, libraries, refactors (fast, minimal ceremony: problem, desired outcome, non-goals, constraints, success signals).
    2. **Jobs-to-be-Done (JTBD)** — User-facing workflows where context and motivation drive scope (`When <situation>, I want <motivation>, so I can <outcome>`).
    3. **Shape Up Pitch (Appetite & Boundaries)** — Fixed-appetite initiatives needing explicit rabbit holes and no-gos to prevent scope creep.
    4. **Impact Mapping** — Metric- or stakeholder-driven goals (`Goal -> Actors -> Impacts -> Deliverables`).
    5. **Working Backwards (PR/FAQ)** — Greenfield/ambitious products requiring sharp external clarity on value and tough assumptions before building.
    6. **Intent / RFC Summary** — Internal platforms, protocols, or infrastructure initiatives.
  - **Stage 2 — Deducing Concrete Details & Slices:**
    1. **User Story Mapping** — Multi-step user journeys (backbone activities -> walking skeleton -> ordered vertical release slices).
    2. **Example Mapping / Specification by Example (Given-When-Then)** — Rule-heavy or edge-case-dense domains (rules -> concrete examples -> open questions).
    3. **SPIDR Vertical Slicing** — Splitting any broad capability into thin end-to-end slices (by Spike, Paths, Interface, Data, or Rules).
    4. **Contract-First / I/O Boundary Deduction** — CLIs, APIs, and libraries (inputs, outputs, invariants, error modes -> concrete examples).
    5. **Lightweight Event Storming** — State-heavy or workflow/event-driven systems (events -> commands -> policies -> boundaries).
    6. **Assumption Mapping / Decision Tree** — High-uncertainty goals (rank riskiest assumptions first and deduce minimal validation slices).
- **Constraints:**
  - Keep `skills/supernature-scope/SKILL.md` compact (`~30–60` lines) and zero-coupled to `.planning/`.
  - Any companion reference file (e.g., `skills/supernature-scope/references/methods.md`) must pass all `docs/skill-review.md` §4 checks (zero personal/repo/harness leaks, zero `.planning/` coupling).
- **Open Design Decisions:**
  1. **Placement & Token Economy:** Inline compact domain-fit cues directly in `skills/supernature-scope/SKILL.md` (stays `<= 60` lines, single file) vs. add an on-demand companion reference `skills/supernature-scope/references/methods.md` (richer trade-off table, zero bloat in `SKILL.md`, vendored automatically by `supernature-sync`).
  2. **Curated Method Subset:** Keep all 6+6 methods above or trim to a tighter 4+4 core set.

## Implementation Checklist

1. Resolve Open Design Decisions 1–2 with the user (inline vs. `references/methods.md`, and final curated method list).
2. Update `skills/supernature-scope/SKILL.md` (and create `skills/supernature-scope/references/methods.md` if chosen) so the agent maps project context to `2–3` established Stage 1 and Stage 2 method options with concise trade-offs before writing.
3. Run a Baseline-vs-Skill dry run per `docs/skill-review.md` §3 on two contrasting repo types (e.g., a CLI tool vs. a user-facing web workflow) to verify domain-appropriate method recommendations without over-prescribing.
4. Doc-Sync `skills/supernature-sync/migration.md` (`## Unreleased`) and `README.md` if the skill summary changes (or record `No documentation affected` with rationale).
5. Run all `docs/skill-review.md` §4 deterministic checks (`wc -lw`, leak grep, `.planning/` coupling grep, symlink check, `check_plan_index.py`, `unittest`) and commit implementation + Doc-Sync atomically.
6. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- `wc -lw skills/supernature-scope/SKILL.md` remains within soft target (`~30–60` lines).
- `grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true` returns empty.
- `grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true` returns empty.
- `find .agents/skills -type l || true` returns empty.
- `python3 skills/supernature-planning/scripts/check_plan_index.py --root .` exits `0` and `unittest` exits `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `skills/supernature-scope/SKILL.md` (and optional `skills/supernature-scope/references/methods.md`), `skills/supernature-sync/migration.md`, `README.md` (if summary changes).
