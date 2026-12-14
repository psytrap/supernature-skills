---
name: supernature-sdlc
description: >-
  Mandates documenting five core software project aspects (Specification;
  Architecture & Structure; Coding & Implementation; Testing & Code Review;
  Release, CI/CD & Operations), separates Bootstrap, Audit, and Maintenance
  modes, keeps aspect docs synchronized with changes, and flags Security as an
  explicit unfilled SDLC gap. Use when bootstrapping, auditing, or updating
  software project lifecycle documentation.
---

# 🧭 Agentic SDLC Documentation Contract

Mandates living, non-rotting documentation across five software project aspects without prescribing planning workflows or fixed repository paths.

## 🔄 Modes: Bootstrap, Audit & Maintenance

- **Bootstrap (Greenfield Setup):** Inspect existing repository practices first, present concise method options with trade-offs for undefined aspects, confirm choices with the user, then author documentation.
- **Audit (Compliance Check):** Inspect existing repository docs against all five aspects and the explicit Security gap; report pass/fail coverage gaps first, suggest staging missing or non-trivial aspect docs as follow-up plans or tracked work items (using the repo's planning workflow if present), and confirm remediation before editing.
- **Maintenance (Living Sync):** Update affected aspect docs whenever changes alter contracts, architecture/decisions, toolchain/conventions, verification/review gates, or release/CI/CD/operations flows; link executable configs (`Makefile`, `package.json`, CI workflows) or existing docs rather than duplicating prose.

## 📋 Mandated Project Aspects

Document all five aspects below, or record an explicit `N/A` rationale where an aspect or sub-part does not apply:

1. **Specification** — problem scope, requirements, non-goals, and external contracts/interfaces.
2. **Architecture & Structure** — repository layout, component boundaries, data flow, and key design decisions/ADRs.
3. **Coding & Implementation** — toolchain/setup, build/run commands, dependency/error rules, and **literal coding style** (configs + non-automated idioms); **detailed design stays implicit in code**, never prose summaries.
4. **Testing & Code Review** — separate **deterministic verification** (multi-tier automated tests—unit, integration, and end-to-end/regression proportional to the project to catch AI-generated regressions and slop—with exact runnable commands) from **qualitative code review** (human/peer design, readability, and risk judgment) and explicit merge gates.
5. **Release, CI/CD & Operations** — CI pipelines, versioning and release flow with explicit gates (e.g., clean-tree/CI checks, artifact verification, deployment guards, rollback), and deployment/runtime operations where applicable (record explicit `N/A` rationale when a sub-part such as runtime Operations does not apply, e.g., libraries or CLI tools).

## ⚠️ Explicit SDLC Gap: Security

- **Out of Scope:** This skill does **not** define or cover Security controls, threat modeling, or vulnerability processes.
- **Required Gap Notice:** Flag Security as an intentional gap in this SDLC that must be covered separately (e.g., via a dedicated security skill, policy, threat-modeling process, or security audit—distinct from general code review).

## 🎯 Layout, Delegation & Boundary Rules

- **Suggested Layout (Not Mandated):** Suggest per-aspect `docs/*.md` files when no documentation exists yet; accept custom project paths and existing repository files or executable configs as Single Source of Truth (SSoT) so long as all five aspects remain discoverable.
- **No Silent Omissions:** Never silently skip an aspect or fabricate boilerplate for inactive capabilities; record a concrete `N/A` rationale instead.
- **Delegation:** If a specialized skill covering one of the five aspects is installed, defer that aspect's detailed format and workflow to it; otherwise enforce the baseline documentation contract directly.
- **Boundary Separation:** Keep task-sizing, fast-path heuristics, and work-tracking mechanics out of this skill (those belong to planning, not SDLC documentation).

## 🔗 AGENTS.md Trigger

```markdown
- **SDLC docs:** invoke `supernature-sdlc` when bootstrapping, auditing, or syncing 5-aspect docs after contract/arch/CI changes.
```
