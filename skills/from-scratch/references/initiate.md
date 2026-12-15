# 🟢 Flow A — Project Initiation & Framing (0 -> 1)

Guide a project from raw idea or unframed repo to lean, build-ready foundations in three human-gated stages.

## 🎯 Stage 1 — Problem, Boundary & Risk Framing

- Read existing repo files first so nothing already written is re-asked.
- Run a focused, plain-language interview (`3–5` sharp questions max; challenge vague assumptions and premature solutioning) to establish:
  - **Purpose & Observable Outcome:** Concrete problem, target users/runtime context, and how success is verified.
  - **Constraints & Appetite:** Stack/platform bounds, offline/performance/dependency limits, and intended lifespan (spike, utility, library, production service).
  - **Explicit Non-Goals:** Capabilities deliberately excluded to prevent agent scope creep.
  - **Riskiest Unknowns:** Core technical or domain assumptions that could fail early.
- Present a concise framing brief and **confirm with the user** before Stage 2.

## ⚙️ Stage 2 — Proportional Method & Foundation Selection (Human Gate)

- Match engineering ceremony to Stage 1's appetite:
  - *Small / crisp scope:* Propose **1 lean baseline** directly for quick confirmation (zero extra directories).
  - *Complex / stateful / high-risk scope:* Present **2–3 contrasting options with concise trade-offs** per relevant axis below and confirm user choices:

1. **Scope & Architecture Capture:** Where boundaries, external contracts/I/O, and structural decisions live (e.g., `README.md` sections, contract/spec docs, ADRs/RFCs, story/journey slices).
2. **Deterministic Verification Strategy:** How an agent proves correctness offline by default (unit/contract suites, golden fixtures, property/invariant checks, CLI smoke checks, static/lint gates, plus explicit gating for live external integrations) and human review expectations.
3. **Domain-Critical Risk & Operational Boundaries:** Address only concerns material to this system (e.g., auth/threat boundaries & secret handling for networked systems; state migrations/rollback for persistent data; versioning/CI/release gates for published packages; resource/determinism bounds for systems code) — explicitly noting intentionally deferred areas instead of generating boilerplate for irrelevant ones.
4. **Iteration & Plan Tracking Convention:** Where active increments and change plans live without bloating hot context (e.g., a rolling `PLAN.md` pruned on completion, numbered plan files with archival, issue IDs + concise design notes, or milestone checklists).

## 🚀 Stage 3 — Lean Anchor Bootstrap & Initial Vertical Slices

- Write **only** the confirmed artifacts (never empty template stubs or prose paraphrasing executable configs):
  - **Entry Framing (`README.md` or chosen vision doc):** Purpose, explicit non-goals, high-level structure, and quickstart commands.
  - **Chosen Engineering Docs / Config Skeletons** from Stage 2.
  - **Always-On Agent Contract (`AGENTS.md`, `<= ~100` lines; add a thin `@AGENTS.md` shim such as `CLAUDE.md` only if a target harness requires it):**
    1. Ordered SSoT map pointing to this repo's real files and configs.
    2. Hard safety, secret-hygiene, offline-test, and domain invariants.
    3. Exact runnable commands (build, offline verify, lint/typecheck, gated live tests) or direct task-runner link.
    4. The repo's chosen plan-approval and truth-sync loop.
- **Initial Vertical Slices:** Decompose initial work into `1–5` ordered, end-to-end vertical increments (`1` slice suffices for minimal single-purpose utilities; larger scopes start with a walking skeleton or highest-risk assumption test, each with clear in/out cut-lines and acceptance signals). Confirm slice order with the user and **stop** until asked to execute Slice 1.
