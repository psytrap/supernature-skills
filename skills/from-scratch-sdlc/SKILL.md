---
name: from-scratch-sdlc
description: >-
  Mandates documenting five core software project aspects (Specification;
  Architecture & Structure; Coding & Implementation; Testing & Code Review;
  Release, CI/CD & Operations), keeps aspect docs synchronized with changes,
  and flags Security as an explicit unfilled SDLC gap. Use when setting up,
  auditing, or updating software project lifecycle documentation.
---

# 🧭 Agentic SDLC Documentation Contract

Mandates living, non-rotting documentation across five software project aspects without prescribing planning workflows or fixed repository paths.

## 📋 Mandated Project Aspects

Document all five aspects below, or record an explicit `N/A` rationale where an aspect or sub-part does not apply. Keep method selection **human-in-the-loop**: inspect existing repository practices first, present concise options with trade-offs for undefined aspects, and confirm the choices with the user before writing documentation.

1. **Specification** — problem scope, requirements, non-goals, and external contracts/interfaces.
2. **Architecture & Structure** — repository layout, component boundaries, data flow, and key design decisions/ADRs.
3. **Coding & Implementation** — local toolchain/setup, build/run commands, coding conventions, error handling, and dependency rules (never prose summaries of implementation code).
4. **Testing & Code Review** — multi-tier test strategy (unit, integration, and end-to-end/regression tiers proportional to the project to catch AI-generated regressions and slop), exact verification commands, and review/merge criteria.
5. **Release, CI/CD & Operations** — CI pipelines, versioning and release flow with explicit gates (e.g., clean-tree/CI checks, artifact verification, deployment guards, rollback), and deployment/runtime operations where applicable (record explicit `N/A` rationale when a sub-part such as runtime Operations does not apply, e.g., libraries or CLI tools).

## ⚠️ Explicit SDLC Gap: Security

- **Out of Scope:** This skill does **not** define or cover Security controls, threat modeling, or vulnerability processes.
- **Required Gap Notice:** Flag Security as an intentional gap in this SDLC that must be covered separately (e.g., via a dedicated security skill, policy, or review process).

## 🎯 Layout, Sync & Delegation Rules

- **Suggested Layout (Not Mandated):** Suggest per-aspect `docs/*.md` files when no documentation exists yet; accept custom project paths and existing repository files or executable configs as Single Source of Truth (SSoT) so long as all five aspects remain discoverable.
- **Living Documentation Sync:** Update affected aspect documentation whenever changes alter behavior/contracts, architecture/decisions, toolchain/conventions, verification/review gates, or release/CI/CD/operations flows; link to executable configs (`Makefile`, `package.json`, CI workflows) or existing repository docs rather than duplicating code, command lists, dependency rules, or schemas across files.
- **No Silent Omissions:** Never silently skip an aspect or fabricate boilerplate for inactive capabilities; record a concrete `N/A` rationale instead.
- **Delegation:** If a specialized skill covering one of the five aspects is installed, defer that aspect's detailed format and workflow to it; otherwise enforce the baseline documentation contract directly.
- **Boundary Separation:** Keep task-sizing, fast-path heuristics, and work-tracking mechanics out of this skill (those belong to planning, not SDLC documentation).

## 🔗 AGENTS.md Trigger

None required. This skill activates on demand via its frontmatter `description` when setting up, auditing, or updating software project lifecycle documentation.
