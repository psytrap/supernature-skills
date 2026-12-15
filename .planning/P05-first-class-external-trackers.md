# 🧭 P05 — Elevate External Issue Trackers (`GitHub`, `Jira`, `Linear`) as First-Class Option

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Remove the in-repo / `"team repos with existing trackers"` bias in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) so external tracking tools (`GitHub Issues`, `Jira`, `Linear`, etc.) are always surfaced as a peer third option alongside `.planning/` and rolling `PLAN.md` (plus inline/ephemeral for spikes), and define clean agent-constraint rules for external trackers across `references/{initiate,iterate,align}.md` (and `references/methods.md` when `P04` runs).
- **Cut-Line (Out of Scope):** Do not hardcode vendor-specific CLI binaries or MCP tool names as required dependencies; keep default test suites `100%` offline and gate remote tracker writes behind human approval.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Root Cause Found in Day-0 Walkthrough:** Three phrasings in [initiate.md](../skills/from-scratch/references/initiate.md) caused agents to filter out external trackers on solo or greenfield projects:
  1. Mentioning only `.planning/` as an opt-in override on crisp scopes.
  2. Asking `"how active plans live in-repo"`, presupposing in-repo Markdown plan files.
  3. Narrowing external trackers to `"(best for team repos with existing trackers)"`.
- **Agent-Safe External Tracking Contract:**
  - **Initiation (`initiate.md`):** Always offer external tracking (`GitHub Issues`, `Jira`, `Linear`, etc.) as a peer third option alongside `.planning/` and rolling `PLAN.md` (for both solo and team projects). Document the key agent invariant: transient work items/plans live in the external tracker (accessed via CLI/MCP or user-supplied ticket context), while **enduring contracts, architecture, and ADRs remain in-repo** so cold agent sessions never depend on external ticket history to understand the system.
  - **Iteration (`iterate.md`):** Support drafting/presenting slice plans against external tickets without committing transient plan files to git, syncing enduring truth in-repo, and gating remote ticket mutations/closures per `AGENTS.md` / human confirmation.
  - **Alignment (`align.md`):** When external tracking is declared, flag enduring architectural/contract truth trapped only in external tickets (missing from repo docs) or stray transient plan files left in git.
  - **Coordination with `P04` (`methods.md`) & `README.md`:** Ensure `methods.md` Table 4 frames `External Tracker (GitHub Issues, Jira, Linear, etc.)` for both solo and team projects without `"existing team repos only"` gating.
- **Trade-Off:** Keeps git history free of transient planning churn when a user prefers GitHub Issues or Jira, while preserving cold-session agent reliability by requiring enduring specs and decisions to stay in-repo.

## 📋 3. Ordered Atomic Steps

1. Update [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) to remove the in-repo/team-only bias and surface external trackers (`GitHub Issues`, `Jira`, `Linear`, etc.) as a peer option alongside `.planning/` and rolling `PLAN.md`.
2. Update [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md) and [skills/from-scratch/references/align.md](../skills/from-scratch/references/align.md) with external-tracker execution, remote-write gating, and in-repo enduring-truth rules.
3. Sync `skills/from-scratch/references/methods.md` (with `P04`) and verify [README.md](../README.md) wording.
4. Close `P05`: delete `.planning/P05-first-class-external-trackers.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`; all reference line counts `<= 90` and all unit tests pass)
  - `wc -l skills/from-scratch/references/*.md`
- **Truth-Sync Targets:** `skills/from-scratch/references/{initiate,iterate,align}.md` (+ `methods.md` with `P04`), [README.md](../README.md), [.planning/README.md](./README.md).
