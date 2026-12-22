# P05: Add Security Practices & Sanity Checks to `from-scratch`

## Scope
- **Comparison Baseline (`supernature-skills`):**
  - `supernature-baseline` covers only baseline repo hygiene (no committed secrets/tokens/personal paths, `.env.example`, inline dependency policy, human confirmation before destructive/remote mutations).
  - `supernature-sdlc` leaves Security completely out of scope (`## ⚠️ Explicit SDLC Gap: Security`), requiring projects to flag Security as an unfilled gap needing dedicated coverage distinct from general code review.
- **Goal:** Give `from-scratch` practical, proportional AI-agent security sanity checks (secrets, dependency hygiene, trust/auth/input boundaries, CI scanning where applicable) **while preserving `supernature-sdlc`'s epistemic honesty** (explicitly flagging high-risk surfaces that require dedicated human threat modeling or security audit rather than pretending general AI checks are a security audit).
- **Open Choice (defaulting to Option 1 unless changed before execution):**
  1. *(Default)* Add a 4th selectable aspect `### 🛡️ Security` under `## 🩺 Sanity Checks` in `skills/from-scratch/SKILL.md` (+ secret/boundary check in `### 🔀 Diff Review`), so `Workflow` Step 2 can suggest `Security` directly or include it in a comprehensive check.
  2. Distribute 1 security bullet each into existing `### 📄 Docs`, `### 🧪 Testing & Delivery`, and `### 🔀 Diff Review` (no 4th subsection).
  3. Create a separate `skills/from-scratch-security/SKILL.md` module (like `from-scratch-plan`).
- **Non-Goals:** Prescribing enterprise compliance frameworks (SOC2/ISO), cryptography design rules, or pentesting toolchains.
- **Files:** `skills/from-scratch/SKILL.md`, `.agents/skills/from-scratch/SKILL.md`, `README.md`

## Steps
1. Add `### 🛡️ Security` under `## 🩺 Sanity Checks` in `skills/from-scratch/SKILL.md` covering:
   - Secret, credential, and personal-path hygiene plus explicit dependency/supply-chain rules.
   - Explicit trust boundaries, authn/authz assumptions, and untrusted input handling where external input, network traffic, or privileged actions exist.
   - Proportional automated checks where applicable (e.g., secret or dependency/vulnerability scanning in CI).
   - Explicit escalation boundary: flag high-risk surfaces (auth, crypto, payments, untrusted execution, public network exposure) as requiring dedicated human threat modeling or security audit (never treating general AI sanity checks as a full security audit).
2. Update `### 🔀 Diff Review` (to check diffs for leaked secrets, unvetted dependencies, or weakened trust/input/auth boundaries) and include `Security` in `skills/from-scratch/SKILL.md` frontmatter `description` + `Workflow` Step 2 examples.
3. Sync `.agents/skills/from-scratch/SKILL.md` (`1:1` frontmatter parity) and `README.md` (`## 🧭 Skills` table).
4. Run `from-scratch` diff/sanity checks, then close `P05` by deleting `.planning/P05-add-security-practices.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/from-scratch/` (`0` escaping links) and `1:1` `.agents/skills/from-scratch/SKILL.md` frontmatter parity.
- Hygiene check (no secrets or personal paths) and `README.md` doc sync with `skills/from-scratch/SKILL.md`.
