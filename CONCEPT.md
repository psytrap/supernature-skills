# 🧭 Concept Notes — Open Topics for Evaluation

## 📝 Skill-Authoring Governance (Style & Token Budget)

- **Topic:** Cross-skill authoring standards (telegraphic constraint style vs. fuller procedural prose, line/token caps, and optional progressive-disclosure `references/`).
- **Boundary:** Out of scope for both `agentic-sdlc` (software-project lifecycle documentation) and `planning` (plan lifecycle governance). Evaluate later as a repo-level rule in `AGENTS.md` or as a dedicated skill-authoring skill.
- **Current Baseline:** Soft size/style guidelines and hard skill quality invariants are documented in [docs/skill-review.md](./docs/skill-review.md) (`P06`); stricter cross-skill authoring rules remain deferred.

## 📚 Reference: Governance Skills in `supernature-skills`

Inventory for evaluation in `P03` (sourced from `supernature-skills` Cross-Cutting Governance catalog and `.planning/index.md`).

### 🟢 Created Governance Skills

| Skill | Scope in `supernature-skills` | Notes in `from-scratch-skills` |
| :--- | :--- | :--- |
| `execution-hygiene` | Session hygiene: atomic writes, minimal narration, incremental checks, `3+` step tracking, subagent summary caps, advisory compaction/model-fit cues. | Merged into `skills/agentic-baseline/` (`P05`, harness-agnostic; advisory cues excluded). |
| `method-calibration` | Audits archetype, maturity, risk surface, and active practices to right-size and document SDLC, design, and governance methods. | Not adopted yet (`P26` refinement pending in `supernature-skills`). |
| `planning` | Stateless `.planning/P<NN>-<slug>.md` lifecycle, flat `.planning/README.md` index sync, minimal `AGENTS.md` trigger, Doc-Sync DoD, ISO-week archival. | Reworked from `supernature-skills` (`skills/planning/`, `P04`, `P09`). |
| `project-contract` | Blueprint for `AGENTS.md` / `docs/AGENTS.md` contracts, `CLAUDE.md` shim, ordered SSoT hierarchy, hard invariants, canonical verification commands, cloud/local split. | Merged into `skills/agentic-baseline/` (`P05`). |
| `skill-template` | Starter `SKILL.md` scaffold, directory layout, telegraphic constraint style, modularity invariant, and authoring checklist. | Not adopted yet (relates to Skill-Authoring Governance above). |

### 🟡 Planned Governance Skills

| Planned Skill / Plan | Scope in `supernature-skills` |
| :--- | :--- |
| `cascade-setup` (`P11`) | Guided setup/installation of a rules-and-skills cascade at project, global, or hybrid host scope. |
| `release-and-deployment-gates` (`P20`) | Bundle allowlists, staging/prod guards, remote CI/round-trip checks, and rollback runbooks. |
| `security-baseline` (`P21`) | Minimal cross-cutting baseline security consideration and high-risk escalation (deep security out of scope). |
| `supernature-sdlc` (`P23`) | Generic two-axis SDLC and Governance router with soft-routing modularity (`agentic-sdlc` in `from-scratch-skills` takes a narrower documentation-only scope). |
| `method-calibration` refinement (`P26`) | Follow-up refinement of `method-calibration` once Stage 1 spec, design evaluations, and sibling governance skills land. |

_Other non-skill governance/catalog Plans in `supernature-skills`: `P09` (downstream skill update mechanism), `P10` (global rules/skills audit), `P15` (catalog SemVer & changelog), `P19` (GitHub publishing & CI)._
