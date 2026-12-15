# 🛡️ Design Rationale & Validation

Documents why `from-scratch` enforces AI agent constraints instead of fixed methodologies, its context budgets, deterministic checks, and empirical validation protocol.

## 🎯 Why Invariants vs. Methods

- **Failure Mode of Rigid Templates:** Imposing one planning schema, five fixed documentation files, or a 13-framework menu confuses *agent constraints* with *project methodology*. Small utilities get buried in ceremony; complex services hit artificial boundaries.
- **Adaptive Alternative:** Enforce five structural LLM invariants unconditionally (externalized SSoT, context economy, human decision gates, atomic multi-tier empirical verification, co-evolving truth sync) while letting each project select methods proportional to its scale, domain, and risk.

## 📐 Progressive Context Budgets

- **`skills/from-scratch/SKILL.md`:** Hard cap `<= 75` lines. Loaded whenever the skill activates; holds Layer 1 invariants and the Layer 2 mode router.
- **`skills/from-scratch/references/*.md`:** Hard cap `<= 90` lines per file. Loaded **strictly on demand** for the active flow (`initiate.md`, `iterate.md`, or `align.md`); trivial single-file edits take the fast-path without reading any reference file.
- **`AGENTS.md`:** Hard cap `<= 100` lines so always-on context stays sharp.

## ⚙️ Deterministic Verification Contract

Run after every edit and before any commit or release:

```bash
python3 scripts/verify_skill.py --root .
```

`scripts/verify_skill.py` enforces (with Python 3 stdlib only, `100%` offline):
1. Strict YAML frontmatter (`name` + `description` with `Use when `, zero `version`/`metadata`) and `<= 75` line cap on `skills/from-scratch/SKILL.md`.
2. `1:1` reference integrity (zero broken links, zero orphan `references/*.md` files, each `<= 90` lines).
3. Zero method-dogma leaks, personal home paths, managed HTML markers, or harness-specific tool names across `skills/` and `.agents/`.
4. Zero symlinks under `.agents/` and exact `1:1` frontmatter parity + forwarding link in `.agents/skills/from-scratch/SKILL.md`.
5. `.planning/README.md` `1:1` stateless open-plan parity (and absence of `archive/` or `Status:`/`Progress:` metadata).
6. All offline unit tests in `tests/test_*.py` passing.

## 🧪 Empirical Baseline-vs-Skill Validation

Before tagging a release (`vX.Y`), verify behavioral quality across contrasting scenarios:
1. **Archetype Contrast (Initiation):** Tiny single-purpose CLI (proposes `1` ultra-lean setup) vs. stateful networked service (proposes `2–3` options across contracts, verification, risk boundaries, and tracking).
2. **Existing-Method Iteration:** Feature slice inside a repo using an arbitrary tracking style (adopts the repo's tracking format, enforces approval gate, reproducer/test grounding, root-cause discipline, truth sync, and context pruning).
3. **Alignment & Fast-Path:** Drifting repo audit (`align.md` read-only reality map + human-gated fixes) and trivial 1-line fix (skips `references/*.md` entirely).

## 🚀 Release Convention

Keep `main` continuously shippable (all commits pass `scripts/verify_skill.py --root .` with a clean tree). Tag releases as annotated `vX.Y` only after deterministic checks and empirical validation pass and human confirmation is given.
