# 🛡️ Skill Review Strategy & Quality Criteria

Lightweight manual review rubric, deterministic shell checks, and baseline-vs-skill dry-run protocol to keep [skills/](../skills/) aligned with the project's mission: **modular, lightweight planning and governance skills for agentic coding**.

---

## 🎯 1. Goal & Layer Alignment (Human Rubric)

Evaluate portfolio fit before reviewing internal skill prose:

- **Mission Fit:** Does the skill directly address planning, lifecycle documentation, or agentic-coding governance (rather than domain/language-specific coding or framework runtime tooling)?
- **Layer Fit:** Does this genuinely belong in an **on-demand skill** (`SKILL.md`), or is it better placed in **always-on rules** (`AGENTS.md` / global rules) or a **deterministic script**?
- **Zero Sibling Overlap:** Does the skill maintain a clean, non-overlapping boundary against existing skills ([planning](../skills/planning/SKILL.md), [agentic-sdlc](../skills/agentic-sdlc/SKILL.md), [agentic-baseline](../skills/agentic-baseline/SKILL.md))?
- **Failure-Mode Justification:** Does the skill counter a real, observed agent failure mode rather than introducing speculative multi-phase ceremony?

### 🗺️ Skill Boundary & SSoT Ownership Matrix

Keep `skills/*/SKILL.md` decoupled via generic artifact links while enforcing these catalog-level ownership boundaries during reviews:

| Concern | Primary SSoT Owner | Boundary / Linking Rule |
| :--- | :--- | :--- |
| **Plan lifecycle, pacing, task sizing** | [planning](../skills/planning/SKILL.md) | Out of scope for `agentic-sdlc` and `agentic-baseline`. |
| **Build/verification commands & dependency policy** | Executable configs & project lifecycle docs ([agentic-sdlc](../skills/agentic-sdlc/SKILL.md) Aspects 3–4) | [agentic-baseline](../skills/agentic-baseline/SKILL.md) (`AGENTS.md`) links to existing docs/configs (or holds concise quick-run commands only); never duplicates prose policy. |
| **Repo agent contract (`AGENTS.md`) & standing session habits** | [agentic-baseline](../skills/agentic-baseline/SKILL.md) | Not restated inside `agentic-sdlc` or `planning`. |
| **Security controls & threat modeling** | External *(intentional gap)* | `agentic-sdlc` flags as an unfilled gap; `agentic-baseline` covers only no-secrets-in-git hygiene. |

---

## 📋 2. Skill Quality Criteria

### 🔴 Hard Pass/Fail Invariants

| Criterion | Requirement | Scope / Exemption |
| :--- | :--- | :--- |
| **Frontmatter & Trigger** | Valid YAML frontmatter; `name` matches `skills/<name>/`; `description` defines a clear single-mode trigger (`Use when ...`) without conflating unrelated modes. | All skills. |
| **Modularity & Coupling** | Zero hard `.planning/` coupling and zero hard cross-skill runtime dependencies. | `planning` skill is exempt from the `.planning/` exclusion. |
| **Harness Portability** | Generic phrasing by default; zero hardcoded harness tool names or slash commands (`update_steps`, `update_focus`, `/compact`, `/clear`); harness shims (e.g., `CLAUDE.md`) strictly opt-in. | All skills. |
| **Boundaries & Human Gates** | Intentional gaps/non-goals stated explicitly (never silently omitted); subjective method choices and destructive mutations require human-in-the-loop confirmation. | All skills. |
| **Hygiene & Isolation** | Registered in [README.md](../README.md) (`## 🧩 Skills`); zero personal paths or source-repo leaks; never symlinked into `.agents/skills/`. | All skills. |
| **Scripts & Offline Tests** | Stdlib-first, `chmod +x`, `--help` exits `0`, and offline `unittest` suite under `tests/test_*.py` passing with zero network/credential dependencies. | Script-bearing skills only (`N/A` for instruction-only skills). |

### 🟡 Soft Targets (Size & Style Guidelines)

- **Token Economy:** Target compact, scannable `SKILL.md` files (`~30–60` lines); avoid verbose rationale, redundant recaps, or prose summaries of code/configs.
- **Direct Constraints:** Prefer plain, testable rules and SSoT links over vague guidance or duplicated templates.
- **Authoring Governance Boundary:** Size and style remain soft review targets here; stricter cross-skill authoring standards remain an open evaluation topic in [CONCEPT.md](../CONCEPT.md).

---

## 🧪 3. Baseline-vs-Skill Dry Run (New & Major Skills)

Required for **new skills** and **substantial behavioral edits** (skip for trivial typo, link, or minor wording fixes):

1. **Select Scenario:** Pick `1–2` realistic prompts targeting the skill's failure mode (plus `1` near-miss or sibling-skill prompt when trigger boundaries are close).
2. **Baseline (RED):** Run the prompt in a fresh session *without* the skill; record concrete omissions, drift, or bad defaults.
3. **With Skill (GREEN):** Run the same prompt in a fresh session *with* the skill loaded; confirm the observed failure mode is resolved without over-triggering or ceremony bloat.
4. **Prune:** Remove rules the bare model already follows reliably or that produce no observable gain.

---

## ⚙️ 4. Deterministic Shell Checks

Run these standard CLI checks during any skill or catalog review:

```bash
# Soft size overview
wc -lw skills/*/SKILL.md

# Leaks and hardcoded harness tools/commands (expect empty)
grep -rnE '/home/|psytrap|supernature|update_steps|update_focus|/compact|/clear' skills/ || true

# Unintended .planning/ coupling outside skills/planning (expect empty)
grep -rn '\.planning/' skills/ --exclude-dir=planning || true

# Product-vs-runtime symlink isolation (expect empty)
find .agents/skills -type l || true

# Plan index parity and bundled skill unit tests (expect exit 0)
python3 skills/planning/scripts/check_plan_index.py --root .
python3 -B -m unittest discover -s skills/planning/tests -p 'test_*.py'
```

---

## 🔄 5. Review Cadence & Dispositions

- **When to Review:** Before archiving any Plan that adds a skill, after substantial edits to an existing skill, and periodically across the full [skills/](../skills/) catalog.
- **Dispositions:**
  - **🟢 Pass:** Meets Goal & Layer Alignment and all hard invariants.
  - **🟡 Revise:** Scope fits, but concrete fixes are required (trigger clarity, portability, boundary overlap, or bloat).
  - **🔵 Merge / Re-layer:** Overlaps a sibling skill or belongs in always-on rules (`AGENTS.md` / global rules) or a deterministic script instead of an on-demand skill.
  - **🔴 Drop / Out of Scope:** Fails mission fit or shows no measurable value over the bare model in a dry run.
