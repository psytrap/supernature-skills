---
name: supernature-planning
description: >-
  Standardized stateless Plan creation, scope/pacing governance, flat plan index
  synchronization (`.planning/README.md`), optional roadmapping (`## 🗺️ Roadmap` top section in `.planning/README.md`),
  mandatory documentation sync, and ISO calendar-week archival under `.planning/`.
  Use when creating, updating, executing, or archiving project plans (`P<NN>`),
  synchronizing `.planning/README.md`, or maintaining an opt-in `## 🗺️ Roadmap` section in `.planning/README.md`.
---

# 🧭 Plan Lifecycle & Execution

Lightweight, domain-agnostic Plan workflow under `.planning/P<NN>-<ascii-kebab-slug>.md`.

## 🔗 Minimal AGENTS.md Trigger (For Adopting Repos)

Adopting repositories should keep `AGENTS.md` minimal by adding only a 2-line always-on trigger gate instead of duplicating skill rules:

```markdown
- Before multi-file edits, features, or architectural changes, invoke the `supernature-planning` skill (`.planning/`).
- Never implement a Plan without an explicit user trigger.
```

Keeping only this gate in `AGENTS.md` keeps always-on instructions small while loading full Plan structure, index parity, Doc-Sync, and archival rules on demand from this skill.

## 🎯 Policy, Scope & Stateless Lifecycle

- **Plan-First Gate:** Create a Plan before implementing non-trivial features, multi-file refactorings, architectural changes, or changes touching 3+ files; skip `.planning/` for trivial single-file edits, typos, or pure questions.
- **Explicit Implementation Trigger:** Creating, refining, or updating a Plan never authorizes implementation; start execution only upon an explicit user request (e.g., `execute P09`).
- **Stateless Plans:** Active/pending Plans in `.planning/P<NN>-<ascii-kebab-slug>.md` MUST contain zero internal lifecycle metadata (`Status:`, `Progress:`, `% done`, or current phase tags). Plan state is derived solely from file location (`.planning/` = open; `.planning/archive/<YYYY>-W<NN>/` = archived).
- **Single Flat Index (`.planning/README.md`):** Maintain one flat Markdown table (`| Plan | Summary |`) of open Plans in `.planning/README.md` matching `.planning/P<NN>-*.md` 1:1. Do not split into Active/Pending sections and never link archived Plans in `.planning/README.md`.
- **Mandatory Doc-Sync (DoD):** Sync all affected repository docs (`README.md`, `docs/*.md`, concept/architecture docs, and the `## 🗺️ Roadmap` section in `.planning/README.md` if present) — or record `No documentation affected` with rationale — before finishing implementation or archiving.
- **Atomic Commits:** Separate Plan creation, implementation (+ Doc-Sync), and archival into distinct atomic commits with a clean working tree.

## 📋 4-Section Plan Format

Every `.planning/P<NN>-<ascii-kebab-slug>.md` file MUST use these four sections:

1. `## Context` — Problem statement, scope boundaries, non-goals, and concrete codebase/file anchors.
2. `## Technical Plan & Constraints` — Target architecture, invariants, edge cases, and design rationale.
3. `## Implementation Checklist` — Concrete, file-scoped actionable items (ordered; checkable `[ ]`/`[x]` during execution or clean steps before archival).
4. `## Verification & Doc-Sync` — Exact commands/tests to run, expected outcomes, and explicit Doc-Sync targets (or N/A rationale).

## ⚙️ Operational Procedures

- **Create & Register Plan:**
  1. Pick the next zero-padded sequence number `P<NN>` across `.planning/` and `.planning/archive/`.
  2. Write `.planning/P<NN>-<ascii-kebab-slug>.md` using the 4-section stateless format.
  3. Add `| [P<NN>](./P<NN>-<ascii-kebab-slug>.md) | <short summary> |` to the flat table in `.planning/README.md`.
  4. Verify parity (`check_plan_index.py`) and commit the Plan atomically before stopping.
- **Execute & Doc-Sync:**
  1. Wait for explicit user execution approval; execute checklist items in order and report exact commands/outputs.
  2. Update affected documentation (`README.md`, `docs/*.md`, etc.) or record why none applies.
  3. Run all Plan verification commands plus `check_plan_index.py`; commit implementation + Doc-Sync cleanly.
- **Archive (ISO Calendar Week):**
  1. Determine `<YYYY>-W<NN>` (ISO 8601 week, e.g., `date +%G-W%V`).
  2. Move the completed Plan into `.planning/archive/<YYYY>-W<NN>/P<NN>-<ascii-kebab-slug>.md` (`git mv`).
  3. Remove its link from `.planning/README.md` (never add archive links to `.planning/README.md`).
  4. Verify `check_plan_index.py` passes and commit archival separately from implementation.

## 🗺️ Optional Roadmapping

- **Opt-In by Convention:** Roadmapping is strictly optional and active if and only if a top `## 🗺️ Roadmap` section exists in `.planning/README.md` (never force roadmapping on small repositories; confirm with the user before adding it).
- **Top Section Above Flat Index:** Place `## 🗺️ Roadmap` at the top of `.planning/README.md` directly above the flat `| Plan | Summary |` table (`## 📋 Open Plans`). Keep the flat table 1:1 with open `.planning/P<NN>-*.md` files so `check_plan_index.py` passes.
- **Human-Confirmed Structure & Bare Plan IDs:** Confirm whether to use horizon buckets (`Now` / `Next` / `Later`) or ordered milestones (`M1`, `M2`, ...) during opt-in. Record goal/outcome, coarse dependencies, and optional bare Plan IDs (e.g., `` `P02` `` — never relative `./P*.md` links, which would cause duplicate index entries and break on archival).
- **Stateless & Approval Invariants:** Adding or updating `## 🗺️ Roadmap` never authorizes Plan execution and never introduces `Status:`/`Progress:` metadata into open `P<NN>` Plans. Sync the `## 🗺️ Roadmap` section when completing or archiving a Plan if present.

## 🛡️ Verification Gate

Run the deterministic sanity check before committing Plan changes, implementations, or archival:

```bash
python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning
```

The script verifies 1:1 link parity between `.planning/README.md` and `.planning/P*.md`, rejects archive links in `.planning/README.md`, and fails on any `Status:` or `Progress:` metadata line inside open Plans.
