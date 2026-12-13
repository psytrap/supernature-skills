---
name: planning
description: >-
  Standardized Plan creation, scope/pacing governance, pre-dispatch execution
  sizing, index synchronization, mandatory documentation sync, and ISO
  calendar-week archival under `.planning/`. Use when creating, updating,
  executing, or archiving project plans (`P<NN>`) or synchronizing `.planning/index.md`.
---

# 🧭 Plan Lifecycle & Execution

Domain-agnostic Plan orchestrator under `.planning/P<NN>-<ascii-kebab-slug>.md` (heavyweight alternative: [GSD (`open-gsd/gsd-core`)](https://github.com/open-gsd/gsd-core)).

## 🎯 Policy, Scope & Stateless Lifecycle
- **Scope Boundary & Pacing:** Answer questions, status checks, and read-only lookups directly without a Plan; require a `.planning/P<NN>-<slug>.md` Plan before multi-file edits, features, or architectural changes. The user owns pacing—never invent speculative multi-phase scope; surface open design choices in Section 1 and resolve before implementing.
- **Explicit Implementation Trigger:** Creating or updating a Plan never authorizes implementation; implement only upon explicit user request. Map **1 vertical slice -> 1 Plan** when using slice development (no extra technical-planning layer).
- **Stateless Location Tracking:** Zero `Status:`/`Progress:` lines inside any active `.planning/*.md`. Track active (`Active Plans`) and pending (`Pending Plans`) 1:1 in `.planning/index.md` (zero archive entries). Archive completed Plans via `git mv` to `.planning/archive/<YYYY>-W<NN>/` (`date +%G-W%V`).
- **Mandatory Doc-Sync DoD:** Every Plan lists affected docs (`docs/*.md`, `README.md`) or records `No documentation affected` with rationale; never archive before affected docs sync via SSoT links.

## 📋 4-Section Plan Format
1. `## 1. 🎯 Objective & Scope` — problem, goals, boundaries/non-goals, open design decisions.
2. `## 2. 🧭 Design & Target Files` — design/approach (when non-trivial), target files/symbols, and explicit Affected Documentation.
3. `## 3. 🛠️ Implementation Steps` — ordered steps ending with Doc-Sync, atomic commits, and archival.
4. `## 4. 🛡️ Verification & Edge Cases` — exact commands, edge cases, and Doc-Sync check.

## ⚙️ Operational Procedures
- **Create / Update:** Pick next unused `P<NN>` across `.planning/` and `.planning/archive/**` -> write stateless 4-section Plan -> sync `.planning/index.md` -> commit atomically (`docs(plans): add P<NN> <summary>`), then stop.
- **Pre-Dispatch Sizing:** Default to single linear agent (`<5` files or tightly coupled edits); use parallel disjoint subagents only for non-overlapping write scopes (never 2 concurrent writers on one file/index); never delegate code/spec authoring or verification to lightweight routing tiers.
- **Execute & Archive:** Follow steps in order -> verify all checks -> Doc-Sync -> commit implementation (`<type>: <summary> (P<NN>)`) -> `git mv` Plan to `.planning/archive/$(date +%G-W%V)/`, remove from `.planning/index.md`, commit archival (`docs(plans): archive P<NN> <summary>`).

## 🛡️ Verification Gate
- `python3 <skill-dir>/scripts/check_plan_index.py --root . --allow-missing-planning` (resolving `scripts/check_plan_index.py` relative to the installed `planning` skill directory) exits `0` (`1:1` index parity, zero archive links, zero status metadata).
- Confirm clean working tree (`git status --short` empty) after separate creation, implementation, and archival commits.
