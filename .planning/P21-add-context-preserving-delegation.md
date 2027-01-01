# P21: Add Lightweight `Context-Preserving Delegation` Practice to `practices.md`

## Scope
- **Goal:** Add an opt-in, model- and harness-agnostic `Context-Preserving Delegation` row to `skills/supernature/references/practices.md` and clarify the `Exclusion Filter` so built-in subagent isolation for noisy outputs is not confused with custom multi-agent frameworks/DAGs.
- **Non-Goals:** Adding a default delegation hook to `skills/supernature/SKILL.md` (`Lifecycle Hooks` stays strictly for invoking `supernature` itself), mandating delegation for small/fast repos, tying wording to a single harness command (e.g., `/swarm`), or modifying `supernature-plan`.
- **Files:**
  - `skills/supernature/references/practices.md`

## Steps
1. Confirm category placement in `skills/supernature/references/practices.md` with the user (`4. 🚀 Delivery, Change & Safety Gates` vs. `1. 🎯 Problem Framing & Decomposition`).
2. Update `skills/supernature/references/practices.md`:
   - Clarify the `Exclusion Filter` (`Custom multi-agent orchestration frameworks or rigid DAGs`) so built-in subagent/worker delegation for context hygiene is not falsely excluded.
   - Add the `Context-Preserving Delegation` row (`Practice | Best For | Trade-Off`): offload high-output or long-running tasks (verbose builds, full test suites, CI/hardware runs, broad audits) to isolated subagents/workers when supported by the harness, returning concise summaries to the main thread while keeping quick checks and routine edits inline.
3. Close `P21` by deleting `.planning/P21-add-context-preserving-delegation.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder, valid links, and no secrets or personal paths.
- Wording is concise, proportional (symptom-triggered by noisy/slow verification), and compatible across models and harnesses.
- No docs or `SKILL.md` files affected (`README.md`, `AGENTS.md`, `CHANGELOG.md`).
