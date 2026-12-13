# 🧭 P03 — Evaluate Remaining Governance Gaps & Portfolio Boundaries

## Context

- **What Changed Since Initial Draft:** Much of the original `P03` scope is already implemented and archived:
  - `skills/agentic-sdlc/SKILL.md` (`P01`, `P07`) establishes the 5-aspect SDLC documentation contract and flags Security as an explicit gap.
  - `skills/agentic-baseline/SKILL.md` (`P05`, `P07`) establishes `AGENTS.md` contracts, SSoT hierarchy, hard invariants, canonical commands, no-secrets-in-git hygiene, and standing session-hygiene rules (with global vs. repo placement).
  - `skills/planning/SKILL.md` (`P04`, `P08`, `P09`, plus pending `P10`) establishes stateless Plans, flat table `.planning/README.md`, minimal 2-line `AGENTS.md` trigger, Doc-Sync DoD, ISO-week archival, and `check_plan_index.py`.
  - `docs/skill-review.md` (`P06`) establishes the Goal & Layer Alignment rubric (always-on `AGENTS.md` vs. on-demand `SKILL.md` vs. deterministic script), explicit `Skill Boundary & SSoT Ownership` map, hard pass/fail invariants, soft size/style targets, and Baseline-vs-Skill Dry Run protocol.
- **Remaining Problem:** Several governance topics in `CONCEPT.md` and explicit gaps flagged by existing skills remain unevaluated—specifically Security (`agentic-sdlc` explicit gap), operational Release/Deployment gates vs. Aspect 5 docs, Method Calibration, Skill-Authoring governance (`skill-template` vs. `docs/skill-review.md`), cross-repo setup/distribution (`cascade-setup`), and cross-cutting guardrails (multi-agent coordination, VCS/approval boundaries, supply-chain/dependency hygiene). Without a portfolio-level disposition, future skills risk overlap, ceremony bloat, or leaving the Security gap unaddressed.
- **Scope:** Evaluate only the *remaining* candidate governance topics against the current 3-skill baseline and `docs/skill-review.md` layer-fit rubric, producing a concrete disposition matrix (**Add Skill** / **Keep in `AGENTS.md` or `docs/`** / **Extend Existing Skill** / **Reject as Non-Goal**) to guide subsequent Plans.
- **Non-Goals:**
  - Do not re-litigate already-settled boundaries for `planning`, `agentic-sdlc`, `agentic-baseline`, or `docs/skill-review.md` unless a concrete contradiction is uncovered.
  - Do not author new skills or edit `AGENTS.md` / `skills/*` during this evaluation Plan.
  - Do not duplicate `P02` (SDLC documentation manifest evaluation) or `P10` (optional roadmapping in `planning`).
  - Do not expand into enterprise compliance frameworks (SOC2/ISO) or harness-locked runtime tooling.
- **Codebase Anchors:** `skills/planning/SKILL.md`, `skills/agentic-sdlc/SKILL.md`, `skills/agentic-baseline/SKILL.md`, `docs/skill-review.md`, `CONCEPT.md`, `AGENTS.md`, `README.md`, `.planning/P02-evaluate-sdlc-doc-manifest.md`, `.planning/P10-add-roadmapping-option-to-planning-skill.md`.

## Technical Plan & Constraints

### Evaluation Matrix (Remaining Candidates to Assess)

1. **Security Baseline (explicit `agentic-sdlc` gap):** Evaluate whether a lightweight `security-baseline` skill (threat-surface awareness, auth/input/dependency checks, high-risk escalation) is warranted vs. minimal `AGENTS.md` invariants vs. delegating to external AppSec tooling.
2. **Operational Release & Deployment Gates:** Compare `agentic-sdlc` Aspect 5 (mandates documenting release/CI/deploy gates) against a dedicated operational gate skill (`release-and-deployment-gates` in `CONCEPT.md`). Assess whether procedural gating belongs in a skill or deterministic CI/release scripts.
3. **Method Calibration (`method-calibration` in `CONCEPT.md`):** Assess whether right-sizing SDLC/governance methods by project archetype/maturity/risk needs a dedicated skill or is sufficiently covered by human-in-the-loop selection inside `agentic-sdlc` and `agentic-baseline`.
4. **Skill-Authoring Governance (`CONCEPT.md` §1 & `skill-template`):** Assess whether `docs/skill-review.md` (hard invariants + soft `~30–60` line targets + A/B dry run) is sufficient, or if a repo-local authoring rule / `skill-template` skill is needed.
5. **Rules & Skills Distribution (`cascade-setup` in `CONCEPT.md`):** Assess whether multi-repo / global-vs-project installation and update mechanics belong in this skill catalog or remain out-of-scope harness/tooling concerns.
6. **Unclassified Cross-Cutting Guardrails:** Briefly audit remaining failure modes not clearly owned today—multi-agent / parallel write isolation, VCS/PR approval & branch protection norms, and third-party dependency/supply-chain hygiene—mapping each to the right layer (always-on `AGENTS.md`, existing skill, new skill, deterministic script, or non-goal).

### Evaluation Criteria (Anchored in `docs/skill-review.md`)

- Every candidate must be evaluated on: (a) observed agent failure mode prevented, (b) best enforcement layer (`AGENTS.md` always-on vs. on-demand `SKILL.md` vs. deterministic CLI/CI script), (c) overlap with existing skills (`planning`, `agentic-sdlc`, `agentic-baseline`), and (d) token/ceremony cost vs. benefit.

### Open Design Decisions (Confirm Before Execution)

1. **Evaluation Deliverable Location:** Create a standalone `docs/governance-evaluation.md` (recommended, keeps `docs/` as architectural reference and lets `CONCEPT.md` be pruned cleanly) vs. updating `CONCEPT.md` in place.
2. **Scope Horizon:** Focus strictly on single-agent + subagent local repo governance (recommended default) vs. also evaluating multi-repo distribution and CI/CD release automation.
3. **Follow-Up Action:** End `P03` with a prioritized disposition table only (user decides which follow-up `P<NN>` Plans to open) vs. creating follow-up Plans immediately.

## Implementation Checklist

1. Resolve Open Design Decisions 1–3 with the user before writing the evaluation deliverable.
2. Audit the 6 candidate governance areas against `skills/planning/SKILL.md`, `skills/agentic-sdlc/SKILL.md`, `skills/agentic-baseline/SKILL.md`, `docs/skill-review.md`, and `CONCEPT.md`.
3. Assign each candidate an explicit disposition (**Add Skill**, **Extend Existing Skill**, **Always-On Rule / Doc**, **Deterministic Script**, or **Reject / Non-Goal**) with failure-mode and layer-fit rationale.
4. Write the evaluation deliverable (e.g., `docs/governance-evaluation.md`) and Doc-Sync `CONCEPT.md` (pruning or updating resolved topics and the `supernature-skills` reference table) and `README.md` (if a new `docs/*.md` file is added).
5. Run Section 4 verification checks and commit the evaluation + Doc-Sync atomically (`docs(governance): evaluate remaining governance gaps (P03)`).
6. Archive `.planning/P03-evaluate-governance-concepts.md` via `git mv` into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P03 evaluate governance concepts`).

## Verification & Doc-Sync

- **Verification Checks:**
  - Confirm the deliverable covers all 6 candidate governance areas, explicitly references the existing 3-skill baseline (`planning`, `agentic-sdlc`, `agentic-baseline`) and `docs/skill-review.md`, and assigns a clear layer + disposition to every item.
  - `python3 skills/planning/scripts/check_plan_index.py --root .` exits `0`.
  - `git status --short` is empty after atomic commits.
- **Doc-Sync Targets:** `CONCEPT.md` (update/prune evaluated items) and `README.md` (`## 📂 Repository Structure` if `docs/governance-evaluation.md` is created); update `docs/skill-review.md` only if boundary definitions change.
