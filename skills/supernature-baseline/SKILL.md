---
name: supernature-baseline
description: >-
  Establishes two baseline layers: (1) a repository `AGENTS.md` contract
  (Bootstrap & Audit modes, SSoT hierarchy, hard invariants, canonical commands)
  and (2) standing session-hygiene rules (global vs. repo placement, atomic
  writes, incremental verification, minimal narration, and step tracking). Use
  when bootstrapping a repository's agent rules or auditing an existing
  `AGENTS.md` contract.
---

# 📜 Agentic Baseline: Repository Contract & Session Hygiene

Covers two distinct layers without duplicating rules across files: **(1) Repository `AGENTS.md` Contract** and **(2) Standing Session-Hygiene Rules**.

## 🏛️ Part 1 — Repository Contract (`AGENTS.md`)

- **Bootstrap (Greenfield):** Author root `AGENTS.md` covering the contract below (and confirm Part 2 global-vs-repo placement).
- **Audit (Compliance Check):** Inspect an existing `AGENTS.md` against the budget, SSoT, invariant, and command rules below; report pass/fail gaps first and confirm remediation before editing.
- **Token Budget & Harness Shims:** Keep root `AGENTS.md` `<= 150` lines; move deep domain rules to `docs/AGENTS.md` (linked from root) only in complex repos. Add forwarding shims only when a harness requires one (e.g., `CLAUDE.md` containing `@AGENTS.md` for Claude Code); never duplicate prose rules.

### 🎯 Ordered Source of Truth (SSoT)
Document this conflict-resolution hierarchy in `AGENTS.md`—when artifacts disagree, surface the discrepancy and fix the stale side immediately:
1. Empirical ground truth (normative external specs, wire/hardware traces, golden fixtures).
2. Specification, architecture, and contract documentation.
3. Active work-tracking artifacts (issues, tickets, plans).
4. Implementation code and inline comments.

### 🛡️ Hard Repository Invariants
- **Non-destructive defaults:** Prefer read-only or dry-run paths; require explicit human confirmation before destructive filesystem, database, hardware, or remote mutations.
- **Epistemic honesty:** Separate verified tool/command outputs from hypotheses; never fabricate test results, citations, or silent placeholders.
- **Deterministic offline baseline:** Default test suites must pass offline with zero dependency on live credentials, external networks, dedicated hardware, or user-specific paths.
- **Secrets & dependencies:** Never commit secrets, tokens, or personal home paths (document required variables in `.env.example` or a config table); link to existing dependency-policy docs if present, or state third-party dependency policy concisely inline.

### ⚙️ Canonical Commands & Repo Hygiene
- Expose concise runnable commands (or link to `Makefile`/`package.json`/project docs as SSoT) for: **Offline Unit Suite** (fast, every change), **Static/Lint**, **Build/Package**, and opt-in **Live/Integration** (gated behind an environment flag); never duplicate full setup or test-strategy prose documented elsewhere.
- Optionally define `5–10` core **Domain Glossary** terms to prevent synonym drift and designate one gitignored scratch directory (e.g., `output/` or `tmp/`).
- If sandboxed/remote agents collaborate with a local workstation, document capability ownership and require self-contained handoff context.

## ⚡ Part 2 — Standing Session-Hygiene Rules

Install these habits into **user-global rules** (personal multi-repo workflows, preventing double-loading) or **repo `AGENTS.md`** (self-contained team, OSS, or cloud repos)—confirm placement with the user and never duplicate rules already loaded globally:

- **Atomic writes:** Keep edits small and surgical (`1` primary file/module per step; split large new modules before writing; prefer targeted edits over full rewrites).
- **Incremental verification:** Run the narrowest deterministic test, syntax, or lint check with bounded output after each unit; fix `1` root cause per step; delegate only disjoint write scopes to subagents.
- **Minimal narration & resume:** Cap pre-tool narration to `1` sentence; cite file paths and symbols instead of pasting code just written or immediately re-reading a file after a successful edit; on interruption, resume at the next incomplete unit with zero recap.
- **Progress tracking (`3+` steps):** Track tasks with `3+` distinct steps using the harness's native progress tool if available, or a compact `3–8` item checklist (skip for Q&A, lookups, and trivial edits); resolve every item before finishing.
- **Subagent summary caps:** Cap subagent handoffs to concise verified findings (`<= ~200` tokens), never raw logs.

## 🔗 AGENTS.md Trigger

No trigger line is required for bootstrap or audit (activates on demand via frontmatter `description`). When Part 2 standing session-hygiene rules are scoped to `AGENTS.md`, place them inside the managed `AGENTS.md` block (`<!-- supernature-skills:start -->` ... `<!-- supernature-skills:end -->`).
