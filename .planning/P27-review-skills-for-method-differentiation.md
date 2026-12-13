# 🔬 P27 — Review All Skills for Proper Method Differentiation

## Context

- **Problem:** Across the `supernature-*` skill catalog, distinct engineering and evaluation methods are occasionally blurred or used interchangeably — for example, mixing **review** (qualitative design/judgment inspection), **audit** (formal compliance check against a contract/invariant checklist), and **verification/testing** (deterministic execution of assertions), or blending **bootstrap** vs. **audit** and **validation** vs. **verification**. Imprecise method terms cause agents to apply the wrong rigor or skip explicit human/automated gates.
- **Scope:** Conduct a systematic editorial and methodological pass over all five product skills (`supernature-baseline`, `supernature-planning`, `supernature-scope`, `supernature-sdlc`, `supernature-sync`) and `docs/skill-review.md`:
  - Identify every place where distinct methods or modes are conflated.
  - Propose crisp, domain-standard method differentiation per skill with concrete wording edits.
  - Create follow-up Plan(s) under `.planning/` to resolve confirmed findings (keep `P27` itself read-only on `skills/` and `docs/`).
- **Non-Goals:**
  - Do not directly edit `skills/*/SKILL.md` or `docs/skill-review.md` inside `P27` (remediations are tracked in follow-up Plans).
  - Do not turn `SKILL.md` files into academic glossaries or exceed `docs/skill-review.md` §2 soft size targets (`~30–60` lines).
  - Do not split or merge existing skills unless explicitly confirmed by the user.
  - Do not modify archived Plans under `.planning/archive/`.
- **Codebase Anchors:** `skills/supernature-baseline/SKILL.md`, `skills/supernature-planning/SKILL.md`, `skills/supernature-scope/SKILL.md`, `skills/supernature-sdlc/SKILL.md`, `skills/supernature-sync/SKILL.md`, `docs/skill-review.md`, `skills/supernature-sync/migration.md`.

## Technical Plan & Constraints

- **Reference Method Distinctions to Check Across Every Skill:**
  - **Review** (qualitative critique of design, clarity, trade-offs, and fit) vs. **Audit** (systematic compliance check against explicit invariants, contracts, or standards) vs. **Verification / Testing** (deterministic, repeatable execution of automated assertions/checks).
  - **Validation** (confirming we are solving the right goal/problem) vs. **Verification** (confirming the artifact satisfies its specification/invariants).
  - **Bootstrap / Authoring** (greenfield creation) vs. **Audit / Update** (evaluating or migrating existing artifacts).
  - **Elicitation / Framing** (surfacing goals, constraints, non-goals) vs. **Decomposition / Slicing** (deducing concrete behaviors and ordered increments).
- **Initial Anchors to Examine:**
  - `supernature-baseline`: `Bootstrap & Audit` mode separation and Section 4/5 check terminology.
  - `supernature-sdlc`: Aspect 4 (`Testing & Code Review`), `auditing` vs. `updating` docs, and Security gap wording (`review` vs. `audit`).
  - `supernature-scope`: Stage 1 (framing/validation) vs. Stage 2 (decomposition/deduction) method categories (coordinating with `P26`).
  - `supernature-planning`: Verification Gate (`check_plan_index.py`) vs. qualitative plan review.
  - `supernature-sync`: Drift check (`diff`) vs. migration execution vs. update verification.
  - `docs/skill-review.md`: Qualitative Review (§1) vs. Compliance Audit (§2/§4) vs. Empirical Dry Run (§3).
- **Constraints:**
  - Preserve all `docs/skill-review.md` hard invariants (single-mode triggers, zero `.planning/` coupling outside `supernature-planning`, zero leaks, harness-agnostic wording).
  - Present the per-skill findings and proposed edits for human confirmation before mutating `skills/*/SKILL.md`.
- **Settled Design Decisions:**
  1. **Resolution Workflow:** `P27` produces the findings report and creates follow-up Plan(s) under `.planning/` to resolve confirmed findings rather than mutating `skills/` or `docs/` directly.
  2. **Include `docs/skill-review.md`:** Inspect `docs/skill-review.md` alongside all five `skills/*/SKILL.md` files.
- **Open Design Decisions:** None.

## Implementation Checklist

1. Inspect all five `skills/*/SKILL.md` files and `docs/skill-review.md` line-by-line for conflated method terms or mixed operational modes.
2. Produce a concise per-file findings table listing: exact line/quote, conflated methods, crisp distinction, and proposed wording refinement.
3. Create and register follow-up Plan(s) under `.planning/` (and `.planning/README.md`) to resolve the confirmed findings.
4. Verify `check_plan_index.py` and `unittest` pass, commit the follow-up Plan(s) atomically, and record `No documentation affected` (since `P27` itself does not alter `skills/` or `docs/`).
5. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- Per-skill differentiation table covers all five skills (`supernature-baseline`, `supernature-planning`, `supernature-scope`, `supernature-sdlc`, `supernature-sync`) and `docs/skill-review.md`.
- Follow-up Plan(s) are registered in `.planning/README.md` with `check_plan_index.py` exiting `0` and `unittest` exiting `0`.
- `git status --short` is empty after commits.
- Doc-Sync targets: `No documentation affected` during `P27` (remediation edits and Doc-Sync occur in the follow-up Plan(s)).
