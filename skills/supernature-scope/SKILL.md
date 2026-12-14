---
name: supernature-scope
description: >-
  Capture an abstract goal or vision and deductively decompose it into concrete
  behaviors, ordered vertical slices, acceptance criteria, and open decisions
  via a two-round interview and human-in-the-loop method selection before
  technical specs or implementation planning. Use when framing a project's goal
  and non-goals or breaking an abstract idea or initiative into concrete slices.
---

# 🔭 Goal Framing & Detail Deduction

Domain-agnostic upstream workflow turning an abstract goal into concrete, user-observable increments in two rounds without prescribing technical architecture or execution planning.

## 🎯 Entry Routing & Artifact Placement

- **Artifact Placement (Convention Over Config):** Treat `README.md` as the primary location for the abstract goal, intent, and non-goals; place or update decomposed slices and behavioral details in existing roadmap documents or specification skeleton documents when present (accept any existing repository document as SSoT; never duplicate prose across files).
- **Entry Routing:**
  - If no goal framing exists yet (or the user asks to revisit overarching direction) -> start at **Round 1 (Idea Interview)**, confirm the captured goal, then proceed to **Round 2**.
  - If goal framing already exists (and the user brings a new capability or initiative) -> read it as SSoT, verify alignment against stated non-goals, and start at **Round 2**.

## 📋 Two-Round Workflow

1. **Round 1 — Idea Interview (Problem Space):**
   - Interview the user about the basic idea, desired outcome, target audience/context, hard constraints, explicit **non-goals**, key assumptions, and observable success signals—without prematurely forcing methodology jargon.
   - Optionally track Round 1 as its own initial plan/work item via the repository's planning workflow (if present) before moving to Round 2.
2. **Round 2 — Informed Method Selection & Scope Elaboration (Scope Space):**
   - Using Round 1's concrete insights, read [references/methods.md](./references/methods.md): for simple, crisp scopes propose `1` lightweight default directly (e.g., `Problem-Outcome Brief` + `Contract-First` or `SPIDR`) for quick confirmation; for larger or ambiguous initiatives present `2–3` domain-matched methods with concise trade-offs and confirm before writing.
   - Elaborate the scope using the confirmed method: deduce required behaviors/scenarios, partition into ordered self-contained vertical slices with explicit cut-lines (in-scope vs. deferred), define concrete acceptance criteria and edge cases, and surface unresolved scope/UX decisions for user confirmation.
   - Optionally track Round 2 as a second follow-up plan/work item via the repository's planning workflow.

## 🛡️ Boundaries & Handoff

- **Domain-Agnostic:** Applies equally to applications, CLIs, libraries, internal tools, and non-commercial projects; never hardcode one rigid framework.
- **Hard Handoff Line:** Stop at observable behavior, vertical slices, acceptance criteria, and resolved scope decisions. Never prescribe technical architecture, coding conventions, or test tooling (defer to lifecycle/engineering docs) and never create implementation checklists or execution plans (defer to planning workflows).
- **No Silent Assumptions:** Surface contradictions against stated non-goals and unresolved ambiguities before writing artifacts.

## 🔗 AGENTS.md Trigger

None required. This skill activates on demand via its frontmatter `description` when framing an abstract goal or decomposing an initiative into concrete details.
