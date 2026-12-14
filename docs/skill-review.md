# 🛡️ Skill Review Strategy & Quality Criteria

Lightweight qualitative review rubric, compliance audit criteria, empirical baseline-vs-skill validation protocol, and deterministic verification checks to keep [skills/](../skills/) aligned with the project's mission: **modular, lightweight planning and governance skills for agentic coding**.

## 🧭 Method Taxonomy

Keep evaluation and lifecycle methods distinct across this catalog and inside all skills:

1. **Review (Qualitative Critique):** Human/peer judgment on design clarity, mission fit, trade-offs, and proportional scope (§1).
2. **Audit (Compliance Check):** Systematic inspection of existing artifacts against an explicit contract, invariant table, or checklist producing pass/fail gap findings (§2).
3. **Validation (Goal/Problem Fit):** Confirming the right problem and outcome are targeted, including empirical Baseline-vs-Skill dry runs (§3).
4. **Verification / Testing (Deterministic Execution):** Repeatable automated commands, scripts, or test suites proving specification/invariant compliance (§4).
5. **Bootstrap / Authoring vs. Maintenance / Sync:** Creating greenfield contracts/docs vs. auditing or updating existing ones.

---

## 🎯 1. Qualitative Review: Goal & Layer Alignment

Evaluate portfolio fit before reviewing internal skill prose:

- **Mission Fit:** Does the skill directly address planning, lifecycle documentation, or agentic-coding governance (rather than domain/language-specific coding or framework runtime tooling)?
- **Layer Fit:** Does this genuinely belong in an **on-demand skill** (`SKILL.md`), or is it better placed in **always-on rules** (`AGENTS.md` / global rules) or a **deterministic script**?
- **Zero Sibling Overlap:** Does the skill maintain a clean, non-overlapping boundary against existing skills ([supernature-planning](../skills/supernature-planning/SKILL.md), [supernature-sdlc](../skills/supernature-sdlc/SKILL.md), [supernature-baseline](../skills/supernature-baseline/SKILL.md), [supernature-setup](../skills/supernature-setup/SKILL.md), [supernature-scope](../skills/supernature-scope/SKILL.md))?
- **Failure-Mode Justification:** Does the skill counter a real, observed agent failure mode rather than introducing speculative multi-phase ceremony?

### 🗺️ Skill Boundary & SSoT Ownership

Recorded explicitly here (rather than cross-naming skills inside `skills/*/SKILL.md`) so product skills stay decoupled via generic artifact links while maintainers and reviews prevent boundary or SSoT drift:

- **[supernature-planning](../skills/supernature-planning/SKILL.md):** Plan lifecycle, pacing, task sizing, and optional top `## 🗺️ Roadmap` section in `.planning/README.md`.
- **[supernature-sdlc](../skills/supernature-sdlc/SKILL.md):** 5-aspect project docs (SSoT for build/test commands & dependency rules alongside executable configs); flags Security as an unfilled gap.
- **[supernature-baseline](../skills/supernature-baseline/SKILL.md):** `AGENTS.md` contract & standing session habits; links to project docs/configs for commands & dependency policy (no prose duplication) and covers only no-secrets-in-git hygiene.
- **[supernature-setup](../skills/supernature-setup/SKILL.md):** Installs/updates vendored skills under `.agents/skills/` via `VERSION`, OS `diff` drift checks, human-gated per-release migrations (`migration.md`), and managed `AGENTS.md` triggers; v1 excludes post-sync checks, commit format, and offline sources.
- **[supernature-scope](../skills/supernature-scope/SKILL.md):** Upstream abstract goal framing (`README.md` primary, plus existing roadmap/spec skeletons) and human-in-the-loop deductive decomposition into vertical slices, acceptance criteria, and open decisions; stops before technical architecture (`supernature-sdlc`) and execution planning (`supernature-planning`).

---

## 📋 2. Compliance Audit Criteria

### 🔴 Hard Pass/Fail Invariants

| Criterion | Requirement | Scope / Exemption |
| :--- | :--- | :--- |
| **Frontmatter & Trigger** | Valid YAML frontmatter; `name` matches `skills/<name>/`; `description` defines a clear single-mode trigger (`Use when ...`) without conflating unrelated modes. | All skills. |
| **Modularity & Coupling** | Zero hard `.planning/` coupling and zero hard cross-skill runtime dependencies. | `supernature-planning` skill is exempt from the `.planning/` exclusion. |
| **Harness Portability** | Generic phrasing by default; zero hardcoded harness tool names or slash commands (`update_steps`, `update_focus`, `/compact`, `/clear`); harness shims (e.g., `CLAUDE.md`) strictly opt-in. | All skills. |
| **Boundaries & Human Gates** | Intentional gaps/non-goals stated explicitly (never silently omitted); subjective method choices and destructive mutations require human-in-the-loop confirmation. | All skills. |
| **Method Differentiation** | Distinguishes qualitative review, compliance audit, deterministic verification/testing, empirical validation, and bootstrap vs. maintenance modes without conflating them. | All skills. |
| **Convention Over Config** | Skills derive state from existing repository artifacts/conventions or runtime user prompts; never introduce dedicated per-project skill config files or schemas (rare local tweaks use direct edits to vendored `SKILL.md`, handled via `supernature-setup` drift-merge). | All skills. |
| **Hygiene & Isolation** | Registered in [README.md](../README.md) (`## 🧩 Skills`); zero personal paths or source-repo leaks; never symlinked into `.agents/skills/`. | All skills. |
| **Scripts & Offline Tests** | Stdlib-first, `chmod +x`, `--help` exits `0`, and offline `unittest` suite under `tests/test_*.py` passing with zero network/credential dependencies. | Script-bearing skills only (`N/A` for instruction-only skills). |

### 🟡 Soft Targets (Size & Style Guidelines)

- **Token Economy:** Target compact, scannable `SKILL.md` files (`~30–60` lines); avoid verbose rationale, redundant recaps, or prose summaries of code/configs.
- **Direct Constraints:** Prefer plain, testable rules and SSoT links over vague guidance or duplicated templates.
- **Authoring Governance Boundary:** Size and style remain soft review targets here; stricter cross-skill authoring standards remain an open evaluation topic in [CONCEPT.md](../CONCEPT.md).

---

## 🧪 3. Empirical Validation: Baseline-vs-Skill Dry Run

Required for **new skills** and **substantial behavioral edits** (skip for trivial typo, link, or minor wording fixes):

1. **Select Scenario:** Pick `1–2` realistic prompts targeting the skill's failure mode (plus `1` near-miss or sibling-skill prompt when trigger boundaries are close).
2. **Baseline (RED):** Run the prompt in a fresh session *without* the skill; record concrete omissions, drift, or bad defaults.
3. **With Skill (GREEN):** Run the same prompt in a fresh session *with* the skill loaded; confirm the observed failure mode is resolved without over-triggering or ceremony bloat.
4. **Prune:** Remove rules the bare model already follows reliably or that produce no observable gain.

---

## ⚙️ 4. Deterministic Verification Checks

Run these standard CLI checks during any skill or catalog review:

```bash
# Soft size overview
wc -lw skills/*/SKILL.md

# Leaks and hardcoded harness tools/commands (expect empty)
grep -rnE '/home/|psytrap|from-scratch|update_steps|update_focus|/compact|/clear' skills/ || true

# Unintended .planning/ coupling outside skills/supernature-planning (expect empty)
grep -rn '\.planning/' skills/ --exclude-dir=supernature-planning --exclude=migration.md || true

# Product-vs-runtime symlink isolation (expect empty)
find .agents/skills -type l || true

# Plan index parity and bundled skill unit tests (expect exit 0)
python3 skills/supernature-planning/scripts/check_plan_index.py --root .
python3 -B -m unittest discover -s skills/supernature-planning/tests -p 'test_*.py'
```

---

## 🔄 5. Review Cadence & Dispositions

- **When to Review:** Before archiving any Plan that adds a skill, after substantial edits to an existing skill, before cutting a release per [releasing.md](./releasing.md), and periodically across the full [skills/](../skills/) catalog.
- **Dispositions:**
  - **🟢 Pass:** Meets Qualitative Review (§1) and all Compliance Audit hard invariants (§2).
  - **🟡 Revise:** Scope fits, but concrete fixes are required (trigger clarity, portability, boundary overlap, or bloat).
  - **🔵 Merge / Re-layer:** Overlaps a sibling skill or belongs in always-on rules (`AGENTS.md` / global rules) or a deterministic script instead of an on-demand skill.
  - **🔴 Drop / Out of Scope:** Fails mission fit or shows no measurable value over the bare model in a dry run.
