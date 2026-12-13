# 🛡️ P17 — Pre-Publish Privacy, Git History & Hygiene Audit

## Context

- **Problem:** Before publishing `supernature-skills` to a public GitHub repository (`psytrap/supernature-skills`), the working tree, full Git history, commit metadata, and repository hygiene must be audited for privacy leaks (absolute filesystem paths, local OS usernames/hostnames, private emails, credentials/tokens, or stray files) and public-readiness gaps (missing `.gitignore`, `LICENSE`, and skill-review gate verification).
- **Scope:**
  - Audit the working tree (including `.planning/` and `.planning/archive/`) and full Git history (`--all` diffs, commit messages, historical object paths, and author/committer identities) for privacy leaks and unintended artifacts.
  - Audit public-repo readiness: Git commit author/committer identity (history currently uses `psytrap <psytrap@github.com>`), missing `.gitignore` and `LICENSE`, and all `docs/skill-review.md` §4 deterministic checks.
  - Remediate confirmed findings locally (rewriting history only with explicit user approval and a verified local backup) and produce a go/no-go audit report gating `P18`.
- **Non-Goals:**
  - Do not create a GitHub repository, configure `origin`, push commits/tags, or perform remote mutations (deferred to `P18`).
  - Do not rewrite Git history (`git filter-repo`, rebase, or orphan squash) without explicit user approval and a local backup.
  - Do not change product skill behavior beyond fixing confirmed leak or hygiene defects.
- **Codebase Anchors:** `docs/skill-review.md` (§4 deterministic checks), `docs/releasing.md` (Always-Working `main` invariant), `README.md`, `AGENTS.md`, `skills/supernature-sync/migration.md`, `skills/`, `.agents/skills/`, `.planning/` and `.planning/archive/`, `.git/` history.

## Technical Plan & Constraints

- **Audit Dimensions (Working Tree + Full Git History):**
  1. **Absolute Paths & Local Environment Leaks:** Scan working tree, `git log --all -p`, and commit messages for `/home/`, `/Users/`, `/root/`, `C:\`, `file://`, local OS usernames, parent workspace paths, and hostnames. Separate real leaks from intentional generic examples or grep patterns (e.g., `docs/skill-review.md` §4 and archived verification commands).
  2. **Author & Committer Identity Hygiene:** Inspect `git log --all --format='%an <%ae> | %cn <%ce>' | sort -u`. Note: commits currently carry `psytrap <psytrap@github.com>`, which is not a GitHub noreply address (`<id>+psytrap@users.noreply.github.com`) and will not verify or attribute to the `psytrap` GitHub account.
  3. **Secrets, Tokens & Credentials:** Scan working tree and full history for PATs (`ghp_`, `github_pat_`), API keys, private key headers (`BEGIN .* PRIVATE KEY`), `.env` files, or auth tokens.
  4. **Historical Object & File Inventory:** Inspect `git rev-list --all --objects` for accidental binaries, `__pycache__`/`.pyc`, swap/temp files, or oversized files ever committed.
  5. **Internal Notes Review:** Review `.planning/archive/` and commit messages for sibling-repo context or internal notes unsuitable for public publication.
  6. **Public-Repo Baseline & Skill Quality Gates:** Check presence of `.gitignore` and `LICENSE`, and run all `docs/skill-review.md` §4 deterministic checks.
- **Constraints:**
  - Run the audit read-only first and present categorized findings before any mutating or history-rewriting step.
  - If history rewrite is approved, create a local backup clone first, perform the rewrite, and re-run every audit check on the rewritten history.
  - Keep `skills/` free of `psytrap`, `from-scratch`, `/home/`, and harness-specific terms per `docs/skill-review.md` §4.
- **Open Design Decisions:**
  1. **Commit Author/Committer Email:** Keep `psytrap <psytrap@github.com>` history as-is vs. rewrite commit metadata to a GitHub noreply email (`<id>+psytrap@users.noreply.github.com`) and set repo-local `git config user.email`.
  2. **History Strategy:** Publish full cleaned Git history (`P01`–`P16`) vs. squash to a single clean initial public commit.
  3. **Public Repo Hygiene Files:** Add `LICENSE` (e.g., MIT or Apache-2.0) and `.gitignore` (Python/OS artifacts) before publishing vs. defer.
  4. **Archived Plans Visibility:** Publish `.planning/archive/` as-is (after audit sign-off) vs. scrub or exclude archived plans.

## Implementation Checklist

1. Run the read-only privacy and history audit across the working tree, `git log --all -p`, commit messages, author/committer identities, `git rev-list --all --objects`, and `docs/skill-review.md` §4 checks.
2. Present categorized findings (**real leak**, **intentional pattern / false positive**, **public-readiness gap**) to the user.
3. Resolve Open Design Decisions 1–4 with the user.
4. If history rewrite is approved: create a verified local backup clone, execute the approved rewrite (e.g., email rewrite or leak scrub), and configure repo-local `user.name`/`user.email`.
5. If approved: add `.gitignore` and/or `LICENSE` and apply any working-tree remediations in atomic commits.
6. Re-run all Section 4 verification checks on the final working tree and Git history to confirm a clean pass.
7. Doc-Sync affected docs (`README.md`, `docs/skill-review.md`) if any file or audit check changed, or record `No documentation affected` with rationale.
8. Archive this Plan into `.planning/archive/<YYYY>-W<NN>/`, remove its row from `.planning/README.md`, and commit archival atomically.

## Verification & Doc-Sync

- All `docs/skill-review.md` §4 checks pass (`check_plan_index.py` exits `0`, `unittest` exits `0`, symlink/coupling/`skills/` leak greps return empty).
- `git log --all --format='%an <%ae> | %cn <%ce>' | sort -u` matches the approved public commit identity.
- Full-history path, secret, and email scans plus `git rev-list --all --objects` return zero unapproved leaks or stray artifacts.
- `git status --short` is empty after commits.
- Doc-Sync targets: `README.md` (if `LICENSE` or repo structure changes), `docs/skill-review.md` (if leak check patterns expand), or `No documentation affected` with rationale.
