# P05: Add Security & Privacy Practices & Sanity Checks to `supernature`

## Scope
- **Comparison Baseline (legacy `supernature-baseline` / `supernature-sdlc`):**
  - Legacy `supernature-baseline` covered only baseline repo hygiene (no committed secrets/tokens/personal paths, `.env.example`, inline dependency policy, human confirmation before destructive/remote mutations).
  - Legacy `supernature-sdlc` left Security completely out of scope (`## ⚠️ Explicit SDLC Gap: Security`), requiring projects to flag Security as an unfilled gap needing dedicated coverage distinct from general code review.
- **Goal:** Give `supernature` practical, proportional AI-agent security and privacy sanity checks (secrets, dependency hygiene, trust/auth/input boundaries, personal/sensitive data handling, CI scanning where applicable) **while preserving epistemic honesty** (explicitly flagging high-risk security or regulated-privacy surfaces that require dedicated human threat modeling or legal/security review rather than pretending general AI checks are an audit).
- **Open Choice (defaulting to Option 1 unless changed before execution):**
  1. *(Default)* Add a 4th selectable aspect `### 🛡️ Security & Privacy` under `## 🩺 Sanity Checks` in `skills/supernature/SKILL.md` (+ secret/boundary/data-leak check in `### 🔀 Diff Review`), so `Workflow` Step 2 can suggest `Security & Privacy` directly or include it in a comprehensive check.
  2. Distribute 1 security/privacy bullet each into existing `### 📄 Docs`, `### 🧪 Testing & Delivery`, and `### 🔀 Diff Review` (no 4th subsection).
  3. Create a separate `skills/supernature-security/SKILL.md` module (like `supernature-plan`).
- **Non-Goals:** Prescribing enterprise compliance frameworks (SOC2/ISO/GDPR/HIPAA), cryptography design rules, or pentesting toolchains.
- **Files:** `skills/supernature/SKILL.md`, `README.md`

## Steps
1. Add `### 🛡️ Security & Privacy` under `## 🩺 Sanity Checks` in `skills/supernature/SKILL.md` covering:
   - Secret, credential, and personal-path hygiene plus explicit dependency/supply-chain rules.
   - Explicit trust boundaries, authn/authz assumptions, and untrusted input handling where external input, network traffic, or privileged actions exist.
   - Privacy and sensitive-data hygiene where personal or user data is handled (data minimization, no sensitive/PII leaks in logs, errors, telemetry, or test fixtures, and explicit retention/storage boundaries).
   - Proportional automated checks where applicable (e.g., secret or dependency/vulnerability scanning in CI).
   - Explicit escalation boundary: flag high-risk security or regulated-privacy surfaces (auth, crypto, payments, untrusted execution, public network exposure, or regulated personal data) as requiring dedicated human threat modeling, security audit, or privacy review (never treating general AI sanity checks as an audit).
2. Update `### 🔀 Diff Review` (to check diffs for leaked secrets, PII/sensitive-data leaks, unvetted dependencies, or weakened trust/input/auth boundaries) and include `Security & Privacy` in `skills/supernature/SKILL.md` frontmatter `description` + `Workflow` Step 2 examples.
3. Sync `README.md` (`## 🧭 Skills` table).
4. Run `supernature` diff/sanity checks, then close `P05` by deleting `.planning/P05-add-security-practices.md` and removing its row from `.planning/README.md`.

## Verification
- Self-contained `skills/supernature/` folder.
- Hygiene check (no secrets or personal paths) and `README.md` doc sync with `skills/supernature/SKILL.md`.
