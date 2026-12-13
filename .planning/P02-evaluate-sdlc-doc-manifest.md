# 🧭 P02 — Evaluate SDLC Documentation Manifest & Repo Conventions

## 1. 🎯 Objective & Scope

- **Problem:** `from-scratch-sdlc` (`P01`) mandates documenting five software project aspects while only suggesting `docs/*.md`, leaving open how adopting repositories should discover, index, and persist project-specific SDLC decisions (custom doc paths, `N/A` rationales, Security gap disposition, and delegated skills) across sessions without duplicating existing repo conventions.
- **Goals:**
  - Evaluate the six persistence and discovery alternatives:
    1. Dedicated SDLC manifest (e.g., `docs/sdlc.md` linked from `README.md` / `AGENTS.md`).
    2. Inline section in `AGENTS.md`.
    3. Inline section in `README.md`.
    4. Machine-readable manifest (e.g., `.sdlc.yaml` / `sdlc.json`).
    5. Convention-over-configuration (no manifest).
    6. Hybrid (mandate decision content, suggest container with inline fallback for tiny repos).
  - Evaluate how `from-scratch-sdlc` should recognize existing standard files (`README.md`, `CONTRIBUTING.md`, `ARCHITECTURE.md`, `RELEASING.md`, `SECURITY.md`, `AGENTS.md`) and executable configs (`Makefile`, `.github/workflows/`, linter configs, API schemas) as valid SSoT without prose duplication.
  - Produce a concrete recommendation for updating `skills/from-scratch-sdlc/SKILL.md` (or spawning a follow-up Plan).
- **Boundaries & Non-Goals:**
  - Do not block `P01` or modify `skills/from-scratch-sdlc/SKILL.md` during plan creation.
  - Do not pull planning concerns (task-size ceremony routing, fast-paths, plan tracking) or Security control authoring into the SDLC documentation model.
  - Do not build automated CLI manifest validators unless the evaluation explicitly selects a machine-readable manifest.
- **Open Design Decisions:**
  1. **Target Repository Archetypes:** Confirm which repo types the evaluation should optimize for (libraries/CLIs, deployed services, monorepos, skill/doc repos).
  2. **Evaluation Deliverable:** Confirm whether findings are written to a standalone evaluation doc (e.g., `docs/sdlc-manifest-evaluation.md`) or directly drive a revision to `skills/from-scratch-sdlc/SKILL.md`.

---

## 2. 🧭 Architecture & Target Files

- **Reference Inputs (read-only):**
  - `skills/from-scratch-sdlc/SKILL.md` (once `P01` is implemented; or `.planning/P01-create-sdlc-skill.md` if evaluated beforehand)
  - `CONCEPT.md`
- **Target Files:**
  - Confirmed via Open Design Decision 2 (e.g., `docs/sdlc-manifest-evaluation.md` and/or targeted update to `skills/from-scratch-sdlc/SKILL.md`).
- **Affected Documentation:** `CONCEPT.md` and/or `skills/from-scratch-sdlc/SKILL.md` if evaluation outcomes are adopted immediately; otherwise record `No documentation affected` with rationale prior to archival.

---

## 3. 🛠️ Implementation Steps

1. Resolve Open Design Decisions 1–2 with the user.
2. Compare the six manifest/discovery alternatives across cold-start discoverability, always-on token cost, human vs. agent ergonomics, SSoT rot risk, and compatibility with standard root files and executable configs across the target repo archetypes.
3. Document the trade-off matrix, edge-case handling (tiny repos, non-service repos, legacy doc layouts), and concrete recommendation.
4. Doc-Sync: update any affected docs listed in Section 2 (or record `No documentation affected` with rationale).
5. Commit evaluation atomically (`docs(sdlc): evaluate SDLC documentation manifest and conventions (P02)`).
6. Archive `.planning/P02-evaluate-sdlc-doc-manifest.md` via `git mv` into `.planning/archive/$(date +%G-W%V)/`, remove its entry from `.planning/README.md`, verify `check_plan_index.py` exits `0`, and commit archival atomically (`docs(plans): archive P02 evaluate SDLC doc manifest`).

---

## 4. 🛡️ Verification & Edge Cases

- **Verification Commands:**
  - Verify all six alternatives and standard repo conventions (`README.md`, `CONTRIBUTING.md`, `ARCHITECTURE.md`, `RELEASING.md`, `SECURITY.md`, `AGENTS.md`, executable configs) are explicitly evaluated.
  - Run `python3 skills/from-scratch-planning/scripts/check_plan_index.py --root .` (must exit `0`).
  - Run `git status --short` after atomic commits to confirm a clean working tree.
- **Edge Cases:**
  - **Executable configs as SSoT:** Recommended approach must not force prose duplication of `Makefile`, CI workflows, linter configs, or API schemas.
  - **Missing vs. intentional `N/A`:** Must clearly separate forgotten aspects from explicit `N/A` rationale and persist the Security gap disposition.
  - **Repo-size spectrum:** Must avoid meta-file ceremony in trivial repos and always-on prompt bloat in `AGENTS.md` for large repos.
- **Mandatory Doc-Sync Check:** Verify Section 2 affected documentation is synced (or `No documentation affected` recorded with rationale) prior to archival.
