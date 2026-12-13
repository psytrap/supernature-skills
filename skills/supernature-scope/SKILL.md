---
name: supernature-scope
description: >-
  Capture an abstract goal or vision and deductively decompose it into concrete
  behaviors, ordered vertical slices, acceptance criteria, and open decisions
  via human-in-the-loop method selection before technical specs or
  implementation planning. Use when framing a project's goal and non-goals or
  breaking an abstract idea or initiative into concrete slices.
---

# 🔭 Goal Framing & Detail Deduction

Domain-agnostic upstream workflow turning an abstract goal into concrete, user-observable increments without prescribing technical architecture or execution planning.

## 🎯 Entry Routing & Artifact Placement

- **Artifact Placement (Convention Over Config):** Treat `README.md` as the primary location for the abstract goal, intent, and non-goals; place or update decomposed slices and behavioral details in existing roadmap documents or specification skeleton documents when present (accept any existing repository document as SSoT; never duplicate prose across files).
- **Stage Routing:**
  - If no goal framing exists yet (or the user asks to revisit overarching direction) -> run **Stage 1 (Abstract Goal Capture)** first, confirm with the user, then proceed to Stage 2.
  - If goal framing already exists (and the user brings a new capability or initiative) -> read the existing framing as SSoT, verify alignment against stated non-goals, and go straight to **Stage 2 (Detail Deduction)**.

## 🧭 Human-in-the-Loop Method Selection

Never hardcode a single rigid framework (no mandatory PRDs, personas, or story points). Inspect existing repository artifacts and practices first, present `2–3` concise method options with trade-offs suited to the project domain, and confirm the chosen method(s) with the user before writing:

- **Stage 1 examples:** Compact Goal Brief, Problem-Outcome Statement, Jobs-to-be-Done.
- **Stage 2 examples:** User Flows + Vertical Slices, Story Mapping, Behavior/Contract Examples, Decision Tree.

## 📋 Two-Stage Deduction Flow

1. **Stage 1 — Abstract Goal Capture:** Frame the desired outcome, target audience or usage context, hard constraints, explicit **non-goals**, key assumptions/risks, and observable success signals.
2. **Stage 2 — Deductive Detail Decomposition:** Deduce required behaviors and scenarios from the goal, partition them into ordered, self-contained vertical slices with explicit cut-lines (in-scope vs. deferred), define concrete acceptance criteria and edge cases, and surface unresolved scope or UX decisions as concise options with trade-offs for user confirmation.

## 🛡️ Boundaries & Handoff

- **Domain-Agnostic:** Applies equally to applications, CLIs, libraries, internal tools, and non-commercial projects.
- **Hard Handoff Line:** Stop at observable behavior, vertical slices, acceptance criteria, and resolved scope decisions. Never prescribe technical architecture, coding conventions, or test tooling (defer to lifecycle/engineering docs) and never create implementation checklists or execution plans (defer to planning workflows).
- **No Silent Assumptions:** Surface contradictions against stated non-goals and unresolved ambiguities before writing artifacts.

## 🔗 AGENTS.md Trigger

None required. This skill activates on demand via its frontmatter `description` when framing an abstract goal or decomposing an initiative into concrete details.
