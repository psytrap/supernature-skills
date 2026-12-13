#!/usr/bin/env python3
"""Optional deterministic sanity check for `.planning/README.md` vs `.planning/P*.md`.

Verifies 1:1 parity between open `P<NN>-<slug>.md` Plan files and `.planning/README.md`
(or `--index-file`), checks that the index file contains no archive links, and
verifies every open Plan is stateless (zero `Status:` or `Progress:` metadata lines).
"""

import argparse
import os
import re
import sys

PLAN_FILENAME_RE = re.compile(r"^(P\d+)-.+\.md$")
INDEX_LINK_RE = re.compile(r"\[[^\]]+\]\((?:\./)?(P\d+-[^)/]+\.md)\)")
ARCHIVE_LINK_RE = re.compile(r"\[[^\]]+\]\((?:\./)?archive/[^)]+\)")
STATUS_LINE_RE = re.compile(r"^\s*[-*]?\s*\**(status|progress)\**\s*:", re.IGNORECASE)


def find_plans(planning_dir: str) -> dict:
    """Return `{plan_filename: full_path}` for top-level `P<NN>-*.md` files."""
    plans = {}
    for name in sorted(os.listdir(planning_dir)):
        full = os.path.join(planning_dir, name)
        if not os.path.isfile(full):
            continue
        if PLAN_FILENAME_RE.match(name):
            plans[name] = full
    return plans


def find_index_links(index_path: str) -> tuple[dict, list]:
    """Return `({plan_filename: count}, archive_links)` parsed from the index file."""
    counts = {}
    with open(index_path, encoding="utf-8") as f:
        text = f.read()
    for fname in INDEX_LINK_RE.findall(text):
        counts[fname] = counts.get(fname, 0) + 1
    archive_links = ARCHIVE_LINK_RE.findall(text)
    return counts, archive_links


def find_status_metadata(plans: dict) -> list:
    """Return `(filename, lineno, line)` tuples for disallowed status fields."""
    violations = []
    for fname, path in sorted(plans.items()):
        with open(path, encoding="utf-8") as f:
            for lineno, raw in enumerate(f, 1):
                if STATUS_LINE_RE.match(raw):
                    violations.append((fname, lineno, raw.strip()))
    return violations


def check(
    root: str,
    planning_dir: str = ".planning",
    allow_missing: bool = False,
    index_file: str = "README.md",
) -> int:
    """Run all plan-index and statelessness checks; return 0 on pass/skip, 1 on failure."""
    resolved_dir = planning_dir if os.path.isabs(planning_dir) else os.path.join(root, planning_dir)
    if not os.path.isdir(resolved_dir):
        if allow_missing:
            print(f"SKIP: {resolved_dir} not found (--allow-missing-planning)")
            return 0
        print(f"FAIL: planning directory not found: {resolved_dir}")
        return 1

    index_path = os.path.join(resolved_dir, index_file)
    if not os.path.isfile(index_path):
        print(f"FAIL: {index_file} missing inside {resolved_dir}")
        return 1

    plans = find_plans(resolved_dir)
    links, archive_links = find_index_links(index_path)
    problems = []

    for fname in sorted(plans):
        if fname not in links:
            problems.append(f"MISSING FROM INDEX: {fname} exists in {resolved_dir} but is missing from {index_file}")

    for fname, count in sorted(links.items()):
        if fname not in plans:
            problems.append(f"STALE INDEX ENTRY: {index_file} references {fname}, which does not exist in {resolved_dir}")
        if count > 1:
            problems.append(f"DUPLICATE INDEX ENTRY: {fname} appears {count} times in {index_file}")

    for arc in archive_links:
        problems.append(f"FORBIDDEN ARCHIVE ENTRY: {index_file} must not link to archive ({arc})")

    for fname, lineno, text in find_status_metadata(plans):
        problems.append(f"FORBIDDEN STATUS METADATA: {fname}:{lineno}: {text}")

    if problems:
        print(f"FAIL: {len(problems)} plan governance issue(s) in {resolved_dir}:")
        for p in problems:
            print(f"  - {p}")
        return 1

    print(f"OK: {len(plans)} plan(s) in {resolved_dir} match {index_file} 1:1 (stateless)")
    return 0


def main(argv=None) -> int:
    """CLI entrypoint for `check_plan_index.py`."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="repository root (default: current directory)")
    ap.add_argument("--planning-dir", default=".planning", help="planning directory relative to --root or absolute (default: .planning)")
    ap.add_argument(
        "--index-file",
        default="README.md",
        help="index filename inside --planning-dir (default: README.md)",
    )
    ap.add_argument(
        "--allow-missing-planning",
        action="store_true",
        help="exit 0 with SKIP if --planning-dir does not exist (optional sanity-check mode)",
    )
    args = ap.parse_args(argv)
    return check(os.path.abspath(args.root), args.planning_dir, args.allow_missing_planning, args.index_file)


if __name__ == "__main__":
    sys.exit(main())
