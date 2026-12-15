# 🧭 P09 — Add Interactive Configuration Check, Conflict Review & Upstream Diff

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Extend Flow C ([skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md)) and its trigger/routing in [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (+ `1:1` shim & [README.md](../README.md)) so asking to **`check from-scratch`** (or `/from-scratch check`, `"check project configuration"`, `"review skill conflicts"`) provides a single read-only configuration & alignment overview, an active **Skills & Rules Conflict Review**, interactive human-gated method reconfiguration, and an optional plain-Git upstream `diff -ru` check.
- **Cut-Line (Out of Scope):** No separate `setup` skill; no `VERSION` files or `migration.md` parser; no HTML managed-block markers (`<!-- ... -->`) in `AGENTS.md`; never clone upstream unless the user explicitly asks to check for skill updates.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Four Capabilities Unified Inside Flow C ([align.md](../skills/from-scratch/references/align.md), `~38` lines, cap `90`):**
  1. **Live Project Configuration & Constraint Table (Local, Zero Network):** Inspect real repo files (`AGENTS.md`, `README.md`, `docs/`, executable configs, `.planning/` or `PLAN.md`) and report one compact table showing the **currently active convention** and **health status** (`🟢 Healthy` | `🟡 Drift / Bloat` | `🔴 Missing Guardrail` | `⚪ Deferred / N/A`) across: Framing & Non-Goals, `AGENTS.md` Contract & Context Budget, Scope/Architecture SSoT, Testing & Pre-Release Staging, Plan/Work Tracking, and Domain Risk Boundaries.
  2. **Skills & Rules Conflict Review (Read-Only):** Scan other skills and rules active in the workspace or harness (`.agents/skills/*`, `.agents/rules/*`, `AGENTS.md`, `CLAUDE.md`, and visible global/plugin skills in context) to flag overlapping triggers, duplicated rule prose, or conflicting workflow directives (e.g., a global `.plans/` skill conflicting with repo `.planning/` or external tracker rules).
  3. **Interactive Reconfiguration & Remediation (Human Gate):** Let the user choose whether to remediate gaps, resolve a rule/skill conflict (e.g., adding an explicit precedence/disambiguation note in `AGENTS.md`), or **switch/reconfigure a project method** (consulting `methods.md` once `P04` lands — e.g., changing tracking method, toggling `.planning/archive/` or `## Roadmap`, or adding a staging check) — executing changes only after explicit confirmation (and staging multi-file cleanups as tracked increments).
  4. **Optional Upstream Skill Diff & Update (On Explicit Request Only):** When asked to check/update `.agents/skills/from-scratch/` against upstream, shallow-clone `--depth 1` to `/tmp` and run `diff -ru <tmp>/skills/from-scratch .agents/skills/from-scratch`: if local edits exist, display the diff and ask (`keep local` | `overwrite` | `merge`); skip/block self-copying if `.agents/skills/from-scratch/SKILL.md` is the upstream repo's own `../../../skills/from-scratch/SKILL.md` forwarding shim.
- **Trade-Off:** Delivers all the high-value visibility and conflict detection of configuration checks inside existing Flow C (`align.md`) without re-introducing multi-skill scraping, lockfiles, or `AGENTS.md` marker surgery.

## 📋 3. Ordered Atomic Steps

1. Update [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (frontmatter `description` + Layer 2 Flow C routing bullet to include configuration check, skill/rule conflict review, reconfiguration, and optional upstream diff; coordinated with `P07`) and sync [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md) `1:1`.
2. Expand [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md) (`<= 45` lines, cap `90`) to cover the Live Configuration & Constraint Table, Read-Only Skills & Rules Conflict Review, Human-Gated Reconfiguration/Remediation, and On-Request Plain-Git Upstream Diff (with upstream-shim self-copy guard).
3. Sync [README.md](../README.md) (`Architecture` Flow C summary + 1-line note under `Install / Update` that `/from-scratch check` or `"check from-scratch configuration"` inspects active conventions, skill conflicts, and optional upstream diffs) and check [docs/design-and-validation.md](../docs/design-and-validation.md).
4. Close `P09`: delete `.planning/P09-add-configuration-and-conflict-check.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`; confirms `1:1` shim parity, zero forbidden tokens/markers, all budgets `<= 75`/`90`/`100`, all unit tests pass)
  - `wc -l skills/from-scratch/SKILL.md skills/from-scratch/references/align.md README.md`
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [.agents/skills/from-scratch/SKILL.md](../.agents/skills/from-scratch/SKILL.md), [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md), [README.md](../README.md), [.planning/README.md](./README.md).
