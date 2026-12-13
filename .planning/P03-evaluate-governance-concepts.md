# 🧭 P03 — Evaluate Governance Concepts for Agentic Coding

## 1. 🎯 Objective & Scope

- **Problem:** `from-scratch-skills` targets basic planning and governance strategies for agentic coding, but the scope, core concepts, and enforcement layers of **governance** (distinct from `planning` and `agentic-sdlc`) have not been evaluated. Without explicit governance boundaries, cross-cutting concerns—such as execution guardrails, verification gates, skill-authoring standards (`CONCEPT.md`), and unfilled gaps like Security—either leak into SDLC/planning skills or remain ad hoc.
- **Goals:**
  - Define crisp domain boundaries separating **Governance**, **Planning**, and **SDLC**.
  - Evaluate candidate governance concepts for real failure-mode prevention vs. ceremony overhead (e.g., autonomy/approval boundaries, blast-radius containment, deterministic verification contracts, context/doc hygiene, skill-authoring rules, and handling external gaps such as Security).
  - Compare enforcement mechanisms across layers: always-on rules (`AGENTS.md`), on-demand governance skills (`skills/`), and deterministic CLI validators/scripts.
  - Produce a concise recommendation of minimal baseline governance primitives and explicit non-goals to inform follow-up Plans.
- **Boundaries & Non-Goals:**
  - Do not author governance skills or edit `AGENTS.md` during plan creation or before evaluation decisions are approved.
  - Do not expand into enterprise compliance frameworks (SOC2/ISO) or vendor-locked agent harness runtimes.
  - Do not duplicate `P01` (`agentic-sdlc`) or `P02` (SDLC documentation manifest evaluation).
- **Open Design Decisions:**
  1. **Governance Scope Horizon:** Confirm whether evaluation focuses strictly on single-agent local coding governance or also includes multi-agent coordination and VCS/release governance.
  2. **Enforcement Model:** Confirm whether candidate governance controls should remain pure Markdown/prompt rules or include lightweight deterministic check scripts.
  3. **Evaluation Deliverable:** Confirm target output location (`docs/governance-evaluation.md`, structured update to `CONCEPT.md`, or direct follow-up Plans).

---

## 2. 🧭 Architecture & Target Files

- **Reference Inputs (read-only):**
  - `AGENTS.md`
  - `CONCEPT.md`
  - `.agents/skills/planning/SKILL.md`
  - `.planning/P01-create-sdlc-skill.md` and `.planning/P02-evaluate-sdlc-doc-manifest.md`
- **Target Files:**
  - Confirmed via Open Design Decision 3 (e.g., `docs/governance-evaluation.md` or structured update to `CONCEPT.md`).
- **Affected Documentation:** `CONCEPT.md` (consolidate/update deferred governance topics such as skill-authoring governance); otherwise record `No documentation affected` with rationale prior to archival.

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–3 with the user.
2. Establish explicit boundaries separating **Governance**, **Planning**, and **SDLC**.
3. Evaluate candidate governance concepts and enforcement layers (`AGENTS.md` always-on invariants, on-demand governance skills, deterministic check scripts) against real agentic coding failure modes and ceremony cost.
4. Incorporate deferred governance topics from `CONCEPT.md` (including skill-authoring governance) and document explicit non-goals.
5. Write the evaluation deliverable and Doc-Sync affected docs (`CONCEPT.md`, or record `No documentation affected` with rationale).
6. Commit evaluation atomically (`docs(governance): evaluate agentic coding governance concepts (P03)`).
7. Archive `.planning/P03-evaluate-governance-concepts.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/index.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P03 evaluate governance concepts`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Confirm the deliverable explicitly separates Governance, Planning, and SDLC, compares enforcement layers (always-on rules, skills, deterministic scripts), and accounts for deferred items in `CONCEPT.md`.
  - Run `python3 .agents/skills/planning/scripts/check_plan_index.py --root .` (must exit `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Instruction dilution / prompt bloat:** Always-on `AGENTS.md` rules must be weighed against context-window degradation as rule volume grows.
  - **Probabilistic vs. deterministic enforcement:** Clearly distinguish guidance enforced only by LLM compliance from invariants backed by deterministic exit codes.
  - **Boundary creep:** Ensure governance concepts do not re-absorb SDLC documentation mandates (`P01`/`P02`) or plan-lifecycle procedures (`.agents/skills/planning/`).
- **Mandatory Doc-Sync Check:** Verify Section 2 affected documentation (`CONCEPT.md` or explicit `No documentation affected` rationale) is synced prior to archival.
