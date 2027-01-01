# P22: Re-Evaluate `supernature` Skills Against SOTA (6-Month Review — 2027-06)

## Scope
- **Goal:** Conduct a 6-month (target: `2027-06`) capability and relevance audit of `supernature` and `supernature-plan` against then-current SOTA coding models and agent harnesses, identifying what to prune (now baseline agent/harness behavior), what to tighten, and what remains structurally necessary.
- **Non-Goals:** Pre-emptively rewriting or deprecating skills before the review; chasing hype or single-vendor harness features.
- **Files:**
  - `skills/supernature/SKILL.md`
  - `skills/supernature/references/practices.md`
  - `skills/supernature-plan/SKILL.md`
  - `skills/supernature-plan/references/`
  - `README.md` *(if `AI Agent Constraints` or `Non-Goals` need updating)*

## Steps
1. **Trigger & Baseline (`2027-06`):** Benchmark current SOTA coding models and harnesses on representative repo scenarios (using `tests/scenarios.md` and real active repos) *with and without* `supernature` / `supernature-plan` loaded.
2. **Audit Each Layer Against SOTA:**
   - **Behavioral guardrails (`skills/supernature/SKILL.md`):** Identify prompt-level checks (e.g., silent guessing, blast radius, basic diff review) that SOTA models/harnesses now handle reliably without explicit prompting, violating the `Restating baseline agent capabilities` non-goal.
   - **Practices catalog (`skills/supernature/references/practices.md`):** Test whether SOTA models still misapply engineering practices in context; prune generic entries models apply reliably on their own, and tighten surviving entries around observable repo/diff symptoms.
   - **Planning module (`skills/supernature-plan/`):** Assess whether file-based planning (`PLAN.md`, `.planning/`) still adds value beyond native harness planning/memory (e.g., cross-agent portability, git-versioned intent).
   - **Durable core:** Check whether the skills should narrow further onto repo-local contracts/boundaries (`Always`/`Ask`/`Never`, non-goals, risk profile) and mechanical verification audits (unmocked tests, fitness functions, test-tampering checks, staging/release gates).
3. **Decide & Split Follow-Ups:** Present concrete **Prune / Keep / Reshape** recommendations to the user; create targeted implementation plans for approved changes (or archive/deprecate obsolete parts).
4. Close `P22` by deleting `.planning/P22-reevaluate-skills-against-sota.md` and removing its row from `.planning/README.md`.

## Verification
- Review backed by empirical comparison (with vs. without skills on SOTA models/harnesses), not assumptions.
- No skill or doc edits made during the audit without explicit user approval.
- Planning index parity preserved in `.planning/README.md` upon closure.
