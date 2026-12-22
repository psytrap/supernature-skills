---
name: from-scratch
description: >-
  Engineering practices discovery, repository sanity checks, and diff review
  for AI coding agents. Use when framing a software problem, discovering or
  codifying engineering practices, auditing docs, tests, or release readiness,
  or reviewing git diffs.
---

# 🧭 from-scratch

## 🧭 Workflow
When triggered, stay read-only and cite files before editing anything (if the user asks directly for a specific aspect or a comprehensive check, run it right away):
1. **Baseline:** Run `## 🎯 Practices & Planning` and report what is **in place**, **implicit**, or **missing**.
2. **Suggest Sanity Checks:** Based on repo state and `git status` (e.g., `### 📄 Docs` only when no code exists yet; `### 🔀 Diff Review` when uncommitted changes exist; `### 📄 Docs` + `### 🧪 Testing & Delivery` on existing codebases), suggest targeted `## 🩺 Sanity Checks` aspects or a **comprehensive check** (all applicable aspects) and wait for user selection (alongside any setup/codification approval).
3. **Run Sanity Checks & Evaluate Practices Fit:** Evaluate the selected aspects read-only, assess how well the project's active or codified practices (`.agents/from-scratch.md`) address the findings, report results, and wait for the user to decide what to refine in practices, fix directly, or track as plans.

## 🎯 Practices & Planning
- **Planning:** Check whether proportional planning is configured (`AGENTS.md`, `.planning/README.md`, or `PLAN.md`); cross-reference `from-scratch-plan` to set up or adjust planning.
- **Practices:** Inspect `.agents/from-scratch.md`, `AGENTS.md`, `README.md`, `docs/`, build/lint/test/CI configs, tests, and source files to identify active engineering practices (explicit or implicit) and whether they are linked from `AGENTS.md` (and `.planning/README.md` if present).
  - **Human gate:** Ask the user before creating or updating `.agents/from-scratch.md` or linking it in `AGENTS.md` / `.planning/README.md`.
- **Lifecycle Hooks:** Check for hooks ensuring `from-scratch` runs during the project lifecycle (e.g., `AGENTS.md` rules, plan-closure steps in `.planning/README.md`, or PR/release checklists for diff review and sanity checks); ask the user before adding them.

## 🩺 Sanity Checks

### 📄 Docs
- Check that the problem statement is properly framed, decomposed, and addressed by the project.
- Check that intent, boundaries, non-goals, and external contracts are explicitly documented and accurate to the codebase.
- Check that architecture, structure, and key or irreversible design decisions are explicitly documented so AI agents do not have to infer them from code alone.
- Check `AGENTS.md` and workspace docs for oversized rules, duplicated guidance, or paraphrased build/test configs.
- Check that planning and plan execution are low ceremony.

### 🧪 Testing & Delivery
- Check for proportional multi-tier coverage (static/type/lint, unit, and unmocked integration or end-to-end tests rather than mocked-only suites).
- Check for proportional target-environment staging checks when software ships or runs outside the dev workspace, with live or shared environment checks separated behind explicit flags or human approval.
- Check that release and delivery are properly documented and gated.

### 🔀 Diff Review
- Review pending or recent git diffs to check whether agreed engineering practices are properly applied.
- Check pending or recent git diffs for AI agent failure modes such as silent guessing, uncontrolled blast radius, and artifact drift.
