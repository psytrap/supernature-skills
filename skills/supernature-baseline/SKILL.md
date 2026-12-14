---
name: supernature-baseline
description: >-
  Bootstrap and audit repository agent contracts (`AGENTS.md`, optional
  `docs/AGENTS.md` and forwarding shims) alongside standing session-hygiene
  rules (SSoT hierarchy, hard invariants, canonical commands, atomic writes,
  incremental verification, minimal narration, and step tracking). Use when
  bootstrapping a repository's agent rules or auditing an existing `AGENTS.md`
  contract.
---

# 📜 Agentic Baseline (Bootstrap & Audit)

Establish compact, harness-agnostic repository contracts and standing execution-hygiene rules without duplicating rules across layers or files.

## 🧭 1. Modes, Scope Placement & Contract Layout

- **Bootstrap (Greenfield):** Confirm global-vs-repo placement below and author a new `AGENTS.md` covering §§1–5.
- **Audit (Compliance Check):** Inspect an existing `AGENTS.md` against §§1–4 invariants (`<= 150` lines, SSoT hierarchy, hard invariants, canonical commands, zero duplication); report pass/fail gaps first and confirm remediation before editing.

- **Global vs. Repo Split (Confirm with User):** Place universal session-hygiene habits in user-global rules for personal multi-repo workflows (preventing double-loading), or embed them in `AGENTS.md` when the repository must be self-contained for teammates, open-source contributors, or cloud agents. Never duplicate rules already loaded globally.
- **Token Budget:** Keep root `AGENTS.md` `<= 150` lines; move deep domain rules to `docs/AGENTS.md` (linked from root `AGENTS.md`) only in complex repositories.
- **Optional Harness Shims:** Add forwarding shims only when required by a specific harness (e.g., a minimal `CLAUDE.md` containing `@AGENTS.md` when using Claude Code); never duplicate prose rules across files.

## 🎯 2. Ordered Source of Truth (SSoT)

Document this conflict-resolution hierarchy in `AGENTS.md`—when artifacts disagree, surface the discrepancy and fix the stale side immediately:

1. Empirical ground truth (normative external specs, wire/hardware traces, golden fixtures).
2. Specification, architecture, and contract documentation.
3. Active work-tracking artifacts (issues, tickets, plans).
4. Implementation code and inline comments.

## 🛡️ 3. Hard Repository Invariants

- **Non-destructive defaults:** Prefer read-only or dry-run paths; require explicit human confirmation before destructive filesystem, database, hardware, or remote mutations.
- **Epistemic honesty:** Separate verified tool/command outputs from hypotheses; never fabricate test results, citations, or silent placeholders.
- **Deterministic offline baseline:** Default test suites must pass offline with zero dependency on live credentials, external networks, dedicated hardware, or user-specific paths.
- **Secrets & dependencies:** Never commit secrets, tokens, or personal home paths (document required variables in `.env.example` or a config table); link to existing repository dependency-policy docs if present, or state third-party dependency policy concisely inline (never duplicate prose policy across files).

## ⚙️ 4. Canonical Commands & Repo Hygiene

- Expose concise runnable commands (or link to executable configs such as `Makefile`/`package.json` and existing project docs as SSoT) for: **Offline Unit Suite** (fast, every change), **Static/Lint**, **Build/Package**, and opt-in **Live/Integration** (explicitly gated behind an environment flag); never duplicate full setup or test-strategy prose documented elsewhere.
- Optionally define `5–10` core **Domain Glossary** terms to prevent synonym drift and designate one gitignored scratch directory (e.g., `output/` or `tmp/`).
- If sandboxed/remote agents collaborate with a local workstation, document capability ownership and require self-contained handoff context.

## ⚡ 5. Standing Session-Hygiene Rules

Install these standing habits into global rules or `AGENTS.md` (per Section 1) so they stay active during normal coding sessions without triggering this bootstrap skill:

- **Atomic writes:** Keep edits small and surgical (`1` primary file/module per step; split large new modules before writing; prefer targeted edits over full rewrites).
- **Incremental verification:** Run the narrowest deterministic test, syntax, or lint check with bounded output after each unit; fix `1` root cause per step; delegate only disjoint write scopes to subagents.
- **Minimal narration & resume:** Cap pre-tool narration to `1` sentence; cite file paths and symbols instead of pasting code just written or immediately re-reading a file after a successful edit; on interruption, resume at the next incomplete unit with zero recap.
- **Progress tracking (`3+` steps):** Track tasks with `3+` distinct steps using the harness's native progress tool if available, or a compact `3–8` item checklist (skip for Q&A, lookups, and trivial edits); resolve every item before finishing.
- **Subagent summary caps:** Cap subagent handoffs to concise verified findings (`<= ~200` tokens), never raw logs.

## 🔗 AGENTS.md Trigger

No trigger line is required for bootstrap or audit (activates on demand via frontmatter `description`). When Section 5 standing session-hygiene rules are scoped to `AGENTS.md` per Section 1, place them inside the managed `AGENTS.md` block (`<!-- supernature-skills:start -->` ... `<!-- supernature-skills:end -->`).
