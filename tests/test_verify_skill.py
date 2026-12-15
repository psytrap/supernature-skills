#!/usr/bin/env python3
"""Offline unit tests for scripts/verify_skill.py."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.normpath(os.path.join(TESTS_DIR, ".."))
SCRIPTS_DIR = os.path.join(ROOT_DIR, "scripts")
SCRIPT_PATH = os.path.join(SCRIPTS_DIR, "verify_skill.py")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
import verify_skill as vs  # noqa: E402


def write(path: str, content: str) -> None:
    """Write UTF-8 file, creating parent directories if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def make_repo(
    skill_md=None,
    refs=None,
    shim_md=None,
    agents_md="# Rules\n\nCompact.\n",
    readme_md="# from-scratch\n",
    planning_readme="# Open Plans\n\n| Plan | Summary |\n| :--- | :--- |\n",
    planning_files=None,
) -> str:
    """Build a minimal valid `from-scratch` repository fixture in a temp directory."""
    root = tempfile.mkdtemp(prefix="verify-skill-test-")
    default_desc = "Method-agnostic project lifecycle skill. Use when starting or iterating a project."
    default_skill = (
        f"---\nname: from-scratch\ndescription: >-\n  {default_desc}\n---\n\n"
        "# Lifecycle\n\nRead [references/initiate.md](./references/initiate.md).\n"
    )
    default_shim = (
        f"---\nname: from-scratch\ndescription: >-\n  {default_desc}\n---\n\n"
        "# Shim\n\nRead [SKILL.md](../../../skills/from-scratch/SKILL.md).\n"
    )
    write(os.path.join(root, "skills", "from-scratch", "SKILL.md"), skill_md if skill_md is not None else default_skill)
    ref_map = refs if refs is not None else {"initiate.md": "# Initiate\n\nStage 1.\n"}
    for fname, body in ref_map.items():
        write(os.path.join(root, "skills", "from-scratch", "references", fname), body)
    write(
        os.path.join(root, ".agents", "skills", "from-scratch", "SKILL.md"),
        shim_md if shim_md is not None else default_shim,
    )
    write(os.path.join(root, "AGENTS.md"), agents_md)
    write(os.path.join(root, "README.md"), readme_md)
    write(os.path.join(root, ".planning", "README.md"), planning_readme)
    if planning_files:
        for fname, body in planning_files.items():
            write(os.path.join(root, ".planning", fname), body)
    return root


class VerifySkillTest(unittest.TestCase):
    def test_valid_repo_passes(self):
        root = make_repo()
        try:
            rc, errors = vs.verify_skill(root, run_tests=False)
            self.assertEqual(rc, 0, errors)
            self.assertEqual(errors, [])
        finally:
            shutil.rmtree(root)

    def test_frontmatter_and_budget_errors(self):
        cases = [
            ("name mismatch", "---\nname: wrong\ndescription: Use when testing.\n---\n", "NAME MISMATCH"),
            ("missing use when", "---\nname: from-scratch\ndescription: Lifecycle tool.\n---\n", "TRIGGER FORMAT"),
            (
                "extra version key",
                "---\nname: from-scratch\ndescription: Use when testing.\nversion: 1.0\n---\n",
                "disallowed frontmatter key(s): version",
            ),
            (
                "exceeds skill line cap",
                "---\nname: from-scratch\ndescription: Use when testing.\n---\n" + ("line\n" * 75),
                "SIZE CAP EXCEEDED",
            ),
        ]
        for label, content, expected in cases:
            with self.subTest(label=label):
                root = make_repo(skill_md=content, refs={})
                try:
                    rc, errors = vs.verify_skill(root, run_tests=False)
                    self.assertEqual(rc, 1)
                    self.assertTrue(any(expected in e for e in errors), errors)
                finally:
                    shutil.rmtree(root)

    def test_reference_integrity_and_budget(self):
        root_broken = make_repo(
            skill_md="---\nname: from-scratch\ndescription: Use when testing.\n---\nRead [x](./references/missing.md).\n",
            refs={},
        )
        root_orphan = make_repo(
            refs={"initiate.md": "# Initiate\n", "unused.md": "# Orphan\n"},
        )
        root_long = make_repo(
            refs={"initiate.md": "# Initiate\n" + ("line\n" * 92)},
        )
        try:
            rc_b, err_b = vs.verify_skill(root_broken, run_tests=False)
            self.assertEqual(rc_b, 1)
            self.assertTrue(any("BROKEN REFERENCE" in e for e in err_b), err_b)

            rc_o, err_o = vs.verify_skill(root_orphan, run_tests=False)
            self.assertEqual(rc_o, 1)
            self.assertTrue(any("ORPHAN REFERENCE" in e for e in err_o), err_o)

            rc_l, err_l = vs.verify_skill(root_long, run_tests=False)
            self.assertEqual(rc_l, 1)
            self.assertTrue(any("REF SIZE CAP EXCEEDED" in e for e in err_l), err_l)
        finally:
            shutil.rmtree(root_broken)
            shutil.rmtree(root_orphan)
            shutil.rmtree(root_long)

    def test_dogma_and_hygiene_leaks_fail(self):
        root_ok = make_repo(refs={"initiate.md": "# Init\nOptional `.planning/` directory.\n"})
        root_bad = make_repo(
            refs={
                "initiate.md": "# Init\nUse check_plan_index and supernature and /home/user and update_steps.\n",
            }
        )
        try:
            rc_ok, errors_ok = vs.verify_skill(root_ok, run_tests=False)
            self.assertEqual(rc_ok, 0, errors_ok)

            rc, errors = vs.verify_skill(root_bad, run_tests=False)
            self.assertEqual(rc, 1)
            joined = "\n".join(errors)
            self.assertIn("forbidden 'check_plan_index'", joined)
            self.assertIn("forbidden 'supernature'", joined)
            self.assertIn("forbidden '/home/'", joined)
            self.assertIn("forbidden 'update_steps'", joined)
        finally:
            shutil.rmtree(root_ok)
            shutil.rmtree(root_bad)

    def test_symlink_and_shim_drift_fail(self):
        root = make_repo(
            shim_md=(
                "---\nname: from-scratch\ndescription: Drifted. Use when testing.\n---\n"
                "Read [SKILL.md](../../../skills/from-scratch/SKILL.md).\n"
            )
        )
        try:
            os.symlink("../skills", os.path.join(root, ".agents", "badlink"))
            rc, errors = vs.verify_skill(root, run_tests=False)
            self.assertEqual(rc, 1)
            joined = "\n".join(errors)
            self.assertIn("FORBIDDEN SYMLINK: .agents/badlink", joined)
            self.assertIn("SHIM PARITY", joined)
        finally:
            shutil.rmtree(root)

    def test_planning_parity_statelessness_and_no_archive(self):
        root_ok = make_repo(
            planning_readme="# Open Plans\n\n| Plan | Summary |\n| :--- | :--- |\n| [P01](./P01-sample.md) | Sample |\n",
            planning_files={"P01-sample.md": "# P01\n\n## Context\n\nSample.\n"},
        )
        root_unindexed = make_repo(planning_files={"P01-sample.md": "# P01\n"})
        root_stale = make_repo(
            planning_readme="# Open Plans\n\n| [P99](./P99-ghost.md) | Ghost |\n",
        )
        root_status = make_repo(
            planning_readme="# Open Plans\n\n| [P01](./P01-sample.md) | Sample |\n",
            planning_files={"P01-sample.md": "# P01\nStatus: In Progress\n"},
        )
        root_malformed = make_repo(planning_files={"P1_Bad.md": "# Bad\n"})
        root_archive = make_repo()
        try:
            os.makedirs(os.path.join(root_archive, ".planning", "archive"))

            rc_ok, err_ok = vs.verify_skill(root_ok, run_tests=False)
            self.assertEqual(rc_ok, 0, err_ok)

            for root_bad, expected in [
                (root_unindexed, "MISSING FROM INDEX"),
                (root_stale, "STALE INDEX ENTRY"),
                (root_status, "FORBIDDEN STATUS METADATA"),
                (root_malformed, "MALFORMED PLAN FILENAME"),
                (root_archive, "FORBIDDEN ARCHIVE"),
            ]:
                with self.subTest(expected=expected):
                    rc, errors = vs.verify_skill(root_bad, run_tests=False)
                    self.assertEqual(rc, 1)
                    self.assertTrue(any(expected in e for e in errors), errors)
        finally:
            for d in (root_ok, root_unindexed, root_stale, root_status, root_malformed, root_archive):
                shutil.rmtree(d)

    def test_cli_help_exits_zero(self):
        cp = subprocess.run([sys.executable, SCRIPT_PATH, "--help"], capture_output=True, text=True, check=False)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        self.assertIn("--no-tests", cp.stdout)


if __name__ == "__main__":
    unittest.main()
