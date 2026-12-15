# 🧭 P10 — Remove Layer 1/2 Terms & Clarify `Progressive Loading: Lifecycle Routing`

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Remove the artificial `Layer 1` and `Layer 2` terminology across [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [README.md](../README.md), and [docs/design-and-validation.md](../docs/design-and-validation.md), renaming the `SKILL.md` sections to `## 🛡️ Five AI Agent Invariants (Always Active)` and `## 🔄 Progressive Loading: Lifecycle Routing` so it is clear that progressive loading is routing on demand to `references/*.md` (`0` reference files on fast-path; `1` active workflow reference).
- **Cut-Line (Out of Scope):** Pure structural/heading cleanup (`0` net lines added to `SKILL.md`); no behavioral edits to `references/*.md` or [scripts/verify_skill.py](../scripts/verify_skill.py).

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Headings in [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md):**
  1. `## 🛡️ Five AI Agent Invariants (Always Active)` — always active whenever `SKILL.md` loads.
  2. `## 🔄 Progressive Loading: Lifecycle Routing` — inspects repo state and user intent, then reads **only** the matching `references/*.md` workflow file on demand (or reads **no** `references/*.md` file on fast-path trivial fixes).
- **Doc Sync ([README.md](../README.md) & [docs/design-and-validation.md](../docs/design-and-validation.md)):** Remove `Layer 1` / `Layer 2` labels in `README.md` (`## 🧩 Architecture`) and `docs/design-and-validation.md` (`## 📐 Progressive Context Budgets`), using `Always-Active Invariants (SKILL.md)` and `Progressive Loading: Lifecycle Routing (references/*.md)`.
- **Trade-Off:** Eliminates unnecessary architectural numbering (`Layer 1` / `Layer 2`) while making progressive disclosure (`SKILL.md` routes -> `references/*.md`) self-explanatory.

## 📋 3. Ordered Atomic Steps

1. Update the two section headings in [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) to `## 🛡️ Five AI Agent Invariants (Always Active)` and `## 🔄 Progressive Loading: Lifecycle Routing`.
2. Remove `Layer 1` / `Layer 2` terms in [README.md](../README.md) (`## 🧩 Architecture`) and [docs/design-and-validation.md](../docs/design-and-validation.md) (`## 📐 Progressive Context Budgets`).
3. Verify `grep -rniE 'layer[ -]?[12]' skills/ README.md docs/` returns empty and `python3 scripts/verify_skill.py --root .` exits `0`.
4. Close `P10`: delete `.planning/P10-refine-layer-and-progressive-load-descriptions.md`, remove its row from [.planning/README.md](./README.md) (preserving other open plans), re-run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `grep -rniE 'layer[ -]?[12]' skills/ README.md docs/` (expect empty)
  - `python3 scripts/verify_skill.py --root .` (exits `0`, `7/7` tests pass)
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [README.md](../README.md), [docs/design-and-validation.md](../docs/design-and-validation.md), [.planning/README.md](./README.md).
