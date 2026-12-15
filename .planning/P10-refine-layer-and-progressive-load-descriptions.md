# 🧭 P10 — Refine Layer & Progressive-Load Routing Descriptions

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Clarify the two-layer architecture and progressive-loading mechanics across [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [README.md](../README.md), and [docs/design-and-validation.md](../docs/design-and-validation.md) so it is explicit that **Layer 1 (`SKILL.md`)** holds the always-active AI agent invariants plus the entry **router**, while **progressive loading** is the router selectively loading **Layer 2 (`references/*.md`)** on demand (`0` reference files on fast-path; `1` target reference file for the active flow).
- **Cut-Line (Out of Scope):** Pure structural/terminology clarification (`<= +1` net line in `SKILL.md`); no behavioral edits to `references/*.md` or [scripts/verify_skill.py](../scripts/verify_skill.py).

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Imprecision Fixed:** `SKILL.md` currently titles its router section `## 🔄 Layer 2 — Lifecycle Routing (Progressive Load)` inside `SKILL.md`, conflating the *router* (already loaded inside `SKILL.md`) with *Layer 2* (`references/*.md`, the actual progressively loaded files).
- **Clean Separation:**
  1. **Layer 1 (`SKILL.md`, Loaded on Skill Activation):** The five non-negotiable AI agent invariants + the lightweight routing table.
  2. **Progressive Load via Routing -> Layer 2 (`references/*.md`, Loaded On Demand):** The router inspects repo state and user intent and reads **only** the matching `references/*.md` workflow file (or reads **no** `references/*.md` file on fast-path single-file fixes), keeping inactive flows at `0` context tokens.
- **Doc Alignment:** Sync [README.md](../README.md) (`## 🧩 Architecture`) and [docs/design-and-validation.md](../docs/design-and-validation.md) (`## 📐 Progressive Context Budgets`) `1:1` with this distinction.
- **Trade-Off:** Zero token bloat while preventing both humans and agents from misreading `SKILL.md`'s routing table as Layer 2 itself or pre-loading all `references/*.md` files eagerly.

## 📋 3. Ordered Atomic Steps

1. Update the layer/routing heading and lead-in in [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md) (e.g., `## 🔄 Progressive Routing -> Layer 2 (references/*.md)`) to distinguish always-loaded Layer 1 + router (`SKILL.md`) from on-demand progressively loaded Layer 2 (`references/*.md`).
2. Sync [README.md](../README.md) (`## 🧩 Architecture`) and [docs/design-and-validation.md](../docs/design-and-validation.md) (`## 📐 Progressive Context Budgets`).
3. Run `python3 scripts/verify_skill.py --root .` to confirm `REF_LINK_RE` reference checks, line budgets (`<= 75`/`90`/`100`), shim parity, and unit tests pass.
4. Close `P10`: delete `.planning/P10-refine-layer-and-progressive-load-descriptions.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), re-run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`, `7/7` tests pass)
  - `wc -l skills/from-scratch/SKILL.md README.md docs/design-and-validation.md`
- **Truth-Sync Targets:** [skills/from-scratch/SKILL.md](../skills/from-scratch/SKILL.md), [README.md](../README.md), [docs/design-and-validation.md](../docs/design-and-validation.md), [.planning/README.md](./README.md).
