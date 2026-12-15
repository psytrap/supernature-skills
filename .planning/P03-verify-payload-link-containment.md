# 🧭 P03 — Verify Standalone Skill Payload Link Containment

## 🎯 1. Outcome & Cut-Line

- **Outcome:** Add a deterministic delivery-boundary check in [scripts/verify_skill.py](../scripts/verify_skill.py) (+ unit tests in [tests/test_verify_skill.py](../tests/test_verify_skill.py)) verifying that every Markdown link across `skills/from-scratch/**/*.md` (`SKILL.md` and all `references/*.md`) stays strictly self-contained inside `skills/from-scratch/` and resolves to an existing regular file, and sync [docs/design-and-validation.md](../docs/design-and-validation.md).
- **Cut-Line (Out of Scope):** Do not add network/HTTP link probing (default verification stays `100%` offline); do not modify `skills/from-scratch/**` prose unless a broken or escaping link is found.

## 🏛️ 2. Design, Invariants & Trade-Offs

- **Failure Mode Closed:** `skills/from-scratch/` ships to downstream repos via plain-Git folder copy (`cp -r .../skills/from-scratch .agents/skills/from-scratch`). Currently `verify_skill.py` only checks `references/*.md` links inside `SKILL.md`: a cross-reference typo inside `references/*.md` or a relative link escaping to `../../README.md` or `../../docs/...` passes locally and breaks in every downstream repository.
- **Containment Rule in `scripts/verify_skill.py`:**
  - Scan all `.md` files under `skills/from-scratch/` (ignoring fenced code blocks), extract Markdown link targets `\[[^\]]+\]\(([^)]+)\)`, ignore external schemes (`http://`, `https://`, `mailto:`) and pure `#fragment` anchors, and strip trailing `#fragment` from relative paths.
  - Reject `file://` or absolute `/` filesystem links (`ESCAPING PAYLOAD LINK`).
  - Resolve relative paths via `os.path.normpath(os.path.join(os.path.dirname(fpath), target))`: fail with `ESCAPING PAYLOAD LINK` if `os.path.commonpath([skill_dir, resolved]) != skill_dir`, and fail with `BROKEN PAYLOAD LINK` if `not os.path.isfile(resolved)` or `os.path.islink(resolved)`.
- **Trade-Off:** Performs deterministic offline AST-free path resolution in stdlib Python (`< 5ms`), catching `100%` of broken intra-skill and repo-escaping links without requiring a temporary `git clone` subprocess on every edit.

## 📋 3. Ordered Atomic Steps

1. Add failing unit tests in [tests/test_verify_skill.py](../tests/test_verify_skill.py) covering: (a) relative link escaping `skills/from-scratch/` to an existing root file (`../../README.md`), (b) broken cross-reference link inside `references/*.md` (`./missing.md`), (c) `file://` or `/abs` link, and (d) valid intra-`references/` link (`./iterate.md`) + `https://` / `#anchor` links passing.
2. Implement `check_payload_links(skill_dir, root)` in [scripts/verify_skill.py](../scripts/verify_skill.py) and wire it into `verify_skill()`.
3. Sync [docs/design-and-validation.md](../docs/design-and-validation.md) (`Deterministic Verification Contract` & `Empirical Baseline-vs-Skill Validation` pre-release staging bullet).
4. Close `P03`: delete `.planning/P03-verify-payload-link-containment.md`, remove its row from [.planning/README.md](./README.md) (preserving any other open plans), run `python3 scripts/verify_skill.py --root .`, and commit cleanly.

## 🛡️ 4. Verification & Truth-Sync Targets

- **Verification Commands:**
  - `python3 -B -m unittest discover -s tests -p 'test_*.py' -v` (all tests pass, including new payload link containment tests)
  - `python3 scripts/verify_skill.py --root .` (exits `0`)
- **Truth-Sync Targets:** [docs/design-and-validation.md](../docs/design-and-validation.md), [.planning/README.md](./README.md).
