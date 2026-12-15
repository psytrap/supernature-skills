# 🧭 P06 — Explain Vertical-Slicing Rationale & Allow Deferring Initial Slices

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Update Stage 3 (`Initial Vertical Slices`) in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) so the agent (1) concisely explains **why** it proposes initial vertical slices at the end of bootstrap (preventing big-bang horizontal-layer coding by giving agents thin, end-to-end verifiable increments starting with a walking skeleton or highest-risk assumption), and (2) explicitly offers the option to **defer slicing** so users can close repository bootstrap immediately and carve slices one at a time later via [iterate.md](../skills/from-scratch/references/iterate.md).
- **Cut-Line (Out of Scope):** Do not add another mandatory interview round; keep the rationale explanation to `1` concise sentence so `initiate.md` remains lean (`<= 90`-line cap).

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Why Both Rationale & Deferral Matter:** Proposing `1–5` vertical slices without explaining *why* looks like arbitrary process ceremony, and requiring upfront slice lock-in blocks users who only want clean project framing + `AGENTS.md` foundations before exploring Slice 1 organically. Stating the `1`-sentence agent-constraint rationale lets the human make an informed decision between **confirming/adjusting initial slices now** vs. **deferring slicing to iterative development**.
- **Handoff Continuity (`iterate.md` Step 1):** Ensure [iterate.md](../skills/from-scratch/references/iterate.md) Step 1 explicitly handles both picking the next agreed slice and carving the first slice from scratch when initial slicing was deferred.
- **Trade-Off:** Adds `~1` line to [initiate.md](../skills/from-scratch/references/initiate.md) while eliminating forced upfront roadmap commitment on exploratory or fast-moving projects.

## 📋 3. Ordered Atomic Steps

1. Update Stage 3 (`Initial Vertical Slices`) in [skills/from-scratch/references/initiate.md](../skills/from-scratch/references/initiate.md) to state the `1`-sentence rationale and offer **confirm/adjust slice order now** vs. **defer slicing to iterative development (`iterate.md`)**, stopping before coding either way.
2. Update [skills/from-scratch/references/iterate.md](../skills/from-scratch/references/iterate.md) Step 1 (`0` net lines added) so slice framing explicitly covers both pre-sliced increments and on-demand slicing after deferred initiation.
3. Sync [README.md](../README.md) (`initiate.md` bullet: note optional/deferrable initial vertical slices).
4. Close `P06`: delete `.planning/P06-explain-and-allow-deferring-initial-slices.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 scripts/verify_skill.py --root .` (exits `0`; all reference line counts `<= 90` and all unit tests pass)
  - `wc -l skills/from-scratch/references/initiate.md skills/from-scratch/references/iterate.md README.md`
- **Truth-Sync Targets:** `skills/from-scratch/references/{initiate,iterate}.md`, [README.md](../README.md), [.planning/README.md](./README.md).
