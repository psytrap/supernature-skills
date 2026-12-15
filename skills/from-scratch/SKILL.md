---
name: from-scratch
description: >-
  Method-agnostic software project initiation, problem framing, iterative
  planning, verified development, and repository alignment built around AI
  agent constraints. Use when starting or framing a software project, setting
  up agent-ready repository foundations, planning or executing an iterative
  development slice, or auditing and re-aligning a drifting codebase.
---

# 🧭 Agent-Constrained Software Lifecycle

**Enforce AI agent invariants strictly; keep engineering methods adaptive.** Never impose a fixed planning folder, documentation template, or methodology. Derive conventions from existing repository files or select proportional methods with the human based on scale, domain, and risk.

## 🛡️ Layer 1 — Five AI Agent Invariants (Always Active)

1. **Externalized Single Source of Truth (Stateless Sessions):** Persist intent, explicit non-goals, architectural boundaries, runnable commands, and active iteration state in discoverable repo files — one canonical place per fact. Link executable configs (`Makefile`, `package.json`, `pyproject.toml`, CI workflows) instead of paraphrasing them; when artifacts disagree, surface the conflict and fix the stale side immediately.
2. **Context & Attention Economy:** Finite context degrades reasoning under bloat. Keep always-on rules (`AGENTS.md`) compact (`<= ~100` lines: SSoT map, hard boundaries, runnable commands, iteration workflow); load deep specs on demand; prune or archive finished transient plans out of hot context.
3. **Human Decision Gates (Anti-Premature-Convergence):** Surface unstated assumptions, non-goal conflicts, and concrete option trade-offs *before* committing to scope, methods, architecture, destructive actions, or multi-file edits — then pause for explicit human decision.
4. **Atomic, Multi-Tier Empirical Verification:** Mutate one cohesive unit per step, separate verified command/test outputs from hypotheses, and diagnose root causes before patching failures. Never rely on mocked unit tests alone: require proportional multi-tier checks — fast static/unit checks per edit plus unmocked integration/end-to-end boundary checks before closing (`100%` offline by default; live external integrations gated behind explicit flags).
5. **Co-Evolving Truth Sync:** Any change altering behavior, interfaces, architecture, or workflows updates affected contracts, docs, and active plan state within the same increment.

## 🔄 Layer 2 — Lifecycle Routing (Progressive Load)

Inspect repository state and user intent, then read **only** the matching workflow reference:

- **🟢 Initiate & Frame (`0 -> 1`):** Starting a new project, framing an unframed idea/repo, or establishing agent-ready project foundations -> read [references/initiate.md](./references/initiate.md).
- **🔵 Iterate: Plan & Develop (`1 -> N`):**
  - *Fast-path:* For unambiguous, low-risk single-file fixes (typos, localized bug with clear reproducer, pure Q&A), apply Invariants 4 & 5 directly without planning ceremony.
  - *Feature, refactor, architectural, or multi-file increment:* Read [references/iterate.md](./references/iterate.md).
- **🟡 Align & Audit (Existing / Drifted Repo):** Auditing repository health, resolving doc/code drift, or trimming bloated agent context -> read [references/align.md](./references/align.md).
