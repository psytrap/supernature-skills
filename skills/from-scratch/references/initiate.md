# 🟢 Flow A — Project Initiation & Framing (0 -> 1)

Guide a project from raw idea or unframed repo to lean, build-ready foundations in three human-gated stages.

## 🎯 Stage 1 — Problem, Boundary & Risk Framing

- Read existing repo files first so nothing already written is re-asked.
- Run a focused, plain-language interview (`3–5` sharp questions max; challenge vague assumptions and premature solutioning) to establish:
  - **Purpose & Observable Outcome:** Concrete problem, target users/runtime context, and how success is verified.
  - **Constraints & Target Environment:** Stack/platform bounds, how the software is packaged or deployed, offline/performance limits, and expected lifespan.
  - **Explicit Non-Goals:** Capabilities deliberately excluded to prevent agent scope creep.
  - **Riskiest Unknowns:** Core technical or domain assumptions that could fail early.
- Present a concise framing brief and **confirm with the user** before Stage 2.

## ⚙️ Stage 2 — Proportional Method & Foundation Selection (Human Gate)

- Match engineering ceremony to Stage 1's appetite:
  - *Small / crisp scope:* Propose **1 lean baseline** directly for quick confirmation (zero extra directories, while still letting the user opt into `.planning/` if preferred).
  - *Complex / stateful / high-risk scope:* Present **2–3 contrasting options with concise trade-offs** per relevant axis below and confirm user choices:

1. **Scope & Architecture Capture:** Where boundaries, external contracts/I/O, and structural decisions live (e.g., `README.md` sections, contract/spec docs, ADRs/RFCs, story/journey slices).
2. **Testing & Staging Strategy:** Define offline multi-tier tests — static/type/lint, isolated unit tests, and unmocked integration/end-to-end tests (never mocked-only) — separate from human code review. If the software is packaged, deployed, or executed outside the dev workspace, propose `1–3` proportional pre-release staging checks for that target environment, distinguishing checks the agent can run locally from live or shared environments requiring human approval.
3. **Domain-Critical Risk & Operational Boundaries:** Address only concerns material to this system (e.g., auth/threat boundaries & secret handling for networked systems; state migrations/rollback for persistent data; versioning/CI/release gates for published packages; resource/determinism bounds for systems code) — explicitly noting intentionally deferred areas instead of generating boilerplate for irrelevant ones.
4. **Iteration & Plan Tracking Convention:** Choose how active plans live in-repo without bloating hot context:
   - **Inline / Ephemeral:** Approved in chat, outcomes synced straight to docs (zero tracking files; best for tiny utilities or spikes).
   - **Rolling `PLAN.md`:** Single root file holding only active/upcoming slices; delete completed items on close (best for small single-stream repos).
   - **Structured `.planning/` Directory:** Flat `.planning/README.md` table (`1:1` with open `P<NN>-<slug>.md` files, zero `Status:`/`Progress:` lines inside open plans), **optional `.planning/archive/`** (move finished plans to `archive/`, e.g. `<YYYY>-W<NN>/`, or delete on completion — confirm with user), and **optional top `## Roadmap`** in `.planning/README.md` (`Now`/`Next`/`Later` or milestones citing bare `` `P<NN>` `` IDs rather than relative links that break on archival) (best for multi-slice or architectural projects).
   - **External Issue Tracker + Repo ADRs:** Tracker IDs (GitHub/Linear/Jira) paired with concise in-repo ADRs/RFCs for enduring decisions (best for team repos with existing trackers).

## 🚀 Stage 3 — Lean Anchor Bootstrap & Initial Vertical Slices

- Write **only** the confirmed artifacts (never empty template stubs or prose paraphrasing executable configs):
  - **Entry Framing (`README.md` or chosen vision doc):** Purpose, explicit non-goals, high-level structure, and quickstart commands.
  - **Chosen Engineering Docs / Config Skeletons** from Stage 2.
  - **Always-On Agent Contract (`AGENTS.md`, `<= ~100` lines; add a thin `@AGENTS.md` shim such as `CLAUDE.md` only if a target harness requires it):**
    1. Ordered SSoT map pointing to this repo's real files and configs.
    2. Hard safety, secret-hygiene, offline-test, and domain invariants.
    3. Exact runnable commands for each verification layer (static/lint, unit, offline integration/E2E, local pre-release checks) and gated live/staging commands, or a direct task-runner link.
    4. The repo's chosen plan-approval and truth-sync loop.
- **Initial Vertical Slices:** Decompose initial work into `1–5` ordered, end-to-end vertical increments (`1` slice suffices for minimal single-purpose utilities; larger scopes start with a walking skeleton or highest-risk assumption test, each with clear in/out cut-lines and acceptance signals). Confirm slice order with the user and **stop** until asked to execute Slice 1.
