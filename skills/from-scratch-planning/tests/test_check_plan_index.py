#!/usr/bin/env python3
"""Offline unit tests for check_plan_index.py."""

import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.normpath(os.path.join(TESTS_DIR, "..", "scripts"))
SCRIPT_PATH = os.path.join(SCRIPTS_DIR, "check_plan_index.py")
sys.path.insert(0, SCRIPTS_DIR)
import check_plan_index as cpi  # noqa: E402


def write(path, content):
    """Write UTF-8 file, creating parent directories if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def make_repo(plans=None, index_body=None, index_filename="README.md"):
    """Create a temporary workspace with `.planning/` fixtures."""
    root = tempfile.mkdtemp(prefix="plan-index-test-")
    pdir = os.path.join(root, ".planning")
    os.makedirs(pdir)
    os.makedirs(os.path.join(pdir, "archive", "2026-W50"))
    write(os.path.join(pdir, "archive", "2026-W50", "P01-old.md"), "# P01\nStatus: Done\n")

    plan_map = plans if plans is not None else {
        "P02-first.md": "# P02\n\n## 1. Objective\n",
        "P03-second.md": "# P03\n\n## 1. Objective\n",
    }
    for fname, body in plan_map.items():
        write(os.path.join(pdir, fname), body)

    if index_body is None:
        lines = ["# Plans", ""]
        for fname in sorted(plan_map):
            lines.append(f"- [{fname}](./{fname})")
        index_body = "\n".join(lines) + "\n"
    write(os.path.join(pdir, index_filename), index_body)
    return root


class CheckPlanIndexTest(unittest.TestCase):
    def test_clean_sync_passes(self):
        root = make_repo()
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 0, out.getvalue())
            self.assertIn("2 plan(s)", out.getvalue())
            self.assertIn("match README.md 1:1", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_missing_from_index_fails(self):
        root = make_repo(index_body="- [P02-first.md](./P02-first.md)\n")
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 1)
            self.assertIn("MISSING FROM INDEX: P03-second.md", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_stale_index_entry_fails(self):
        root = make_repo(index_body="- [P02-first.md](./P02-first.md)\n- [P03-second.md](./P03-second.md)\n- [P99-ghost.md](./P99-ghost.md)\n")
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 1)
            self.assertIn("STALE INDEX ENTRY: README.md references P99-ghost.md", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_duplicate_index_entry_fails(self):
        root = make_repo(
            plans={"P02-first.md": "# P02\n"},
            index_body="- [P02-first.md](./P02-first.md)\n- [P02-first.md](./P02-first.md)\n",
        )
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 1)
            self.assertIn("DUPLICATE INDEX ENTRY: P02-first.md appears 2 times", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_archive_link_in_index_fails(self):
        root = make_repo(
            plans={"P02-first.md": "# P02\n"},
            index_body="- [P02-first.md](./P02-first.md)\n- [P01](./archive/2026-W50/P01-old.md)\n",
        )
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 1)
            self.assertIn("FORBIDDEN ARCHIVE ENTRY", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_status_metadata_in_plan_fails(self):
        root = make_repo(
            plans={
                "P02-first.md": "# P02\nStatus: In Progress\n",
                "P03-second.md": "# P03\n- **Progress:** 50%\n",
            }
        )
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 1)
            self.assertIn("FORBIDDEN STATUS METADATA: P02-first.md:2", out.getvalue())
            self.assertIn("FORBIDDEN STATUS METADATA: P03-second.md:2", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_missing_planning_dir_fails_by_default_and_skips_when_allowed(self):
        root = tempfile.mkdtemp(prefix="plan-index-empty-")
        try:
            with redirect_stdout(io.StringIO()):
                self.assertEqual(cpi.check(root, allow_missing=False), 1)
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root, allow_missing=True)
            self.assertEqual(rc, 0)
            self.assertIn("SKIP:", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_non_plan_links_in_readme_are_ignored(self):
        root = make_repo(
            index_body=(
                "# Plans\n\n"
                "See [Architecture](../docs/arch.md) and [Guide](./guide.md).\n\n"
                "- [P02-first.md](./P02-first.md)\n"
                "- [P03-second.md](./P03-second.md)\n"
            )
        )
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 0, out.getvalue())
            self.assertIn("2 plan(s)", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_custom_index_file_cli_flag(self):
        root = make_repo(index_filename="plans.md")
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.main(["--root", root, "--index-file", "plans.md"])
            self.assertEqual(rc, 0, out.getvalue())
            self.assertIn("match plans.md 1:1", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_roadmap_coexists_with_flat_table_index(self):
        root = make_repo(
            index_body=(
                "# Plans\n\n"
                "See [ROADMAP.md](./ROADMAP.md).\n\n"
                "| Plan | Summary |\n"
                "| :--- | :--- |\n"
                "| [P02](./P02-first.md) | First |\n"
                "| [P03](./P03-second.md) | Second |\n"
            )
        )
        try:
            write(os.path.join(root, ".planning", "ROADMAP.md"), "# Roadmap\n\n- `Now`: `P02`, `P03`\n")
            out = io.StringIO()
            with redirect_stdout(out):
                rc = cpi.check(root)
            self.assertEqual(rc, 0, out.getvalue())
            self.assertIn("2 plan(s)", out.getvalue())
        finally:
            shutil.rmtree(root)

    def test_cli_help_exits_zero(self):
        cp = subprocess.run([sys.executable, SCRIPT_PATH, "--help"], capture_output=True, text=True, check=False)
        self.assertEqual(cp.returncode, 0, cp.stderr)
        self.assertIn("--allow-missing-planning", cp.stdout)
        self.assertIn("--index-file", cp.stdout)


if __name__ == "__main__":
    unittest.main()
