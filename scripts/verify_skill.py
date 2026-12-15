#!/usr/bin/env python3
"""Deterministic verification and offline test runner for `from-scratch`."""

import argparse
import os
import re
import subprocess
import sys

MAX_SKILL_LINES = 75
MAX_REF_LINES = 90
MAX_AGENTS_LINES = 100
ALLOWED_FM_KEYS = {"name", "description"}
REF_LINK_RE = re.compile(r"\((?:\./)?references/([a-z0-9-]+\.md)\)")
PLAN_FILENAME_RE = re.compile(r"^P\d+-[a-z0-9][a-z0-9-]*\.md$")
CANDIDATE_PLAN_RE = re.compile(r"^p(?:\d|[._-]).*\.md$", re.IGNORECASE)
PLAN_INDEX_LINK_RE = re.compile(r"\[[^\]]+\]\((?:\./)?(P\d+-[^)/]+\.md)\)")
PLAN_ARCHIVE_LINK_RE = re.compile(r"\[[^\]]+\]\((?:\./)?archive/[^)]+\)")
PLAN_STATUS_LINE_RE = re.compile(r"^\s*[-*]?\s*\**(status|progress)\**\s*:", re.IGNORECASE)
FORBIDDEN_SKILL_TOKENS = (
    "/home/",
    "/Users/",
    "supernature",
    "check_plan_index",
    "<!-- ",
    "update_steps",
    "update_focus",
    "/compact",
    "/clear",
)
FORBIDDEN_DOC_TOKENS = ("/home/", "/Users/", "supernature")


def normalize_ws(text: str) -> str:
    """Collapse whitespace runs into single spaces."""
    return " ".join(text.split())


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str, str | None]:
    """Parse strict YAML frontmatter (`name`, `description`) and return `(fields, body, error)`."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, "missing opening '---' YAML frontmatter delimiter"

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text, "missing closing '---' YAML frontmatter delimiter"

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    fields: dict[str, str] = {}
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if not match:
            return None, body, f"invalid YAML frontmatter line: {raw!r}"
        key, val = match.group(1), match.group(2).strip()
        if key in fields:
            return None, body, f"duplicate frontmatter key: {key}"
        if val in (">", ">-", "|", "|-"):
            block: list[str] = []
            i += 1
            while i < len(fm_lines):
                nxt = fm_lines[i]
                if nxt == "" or nxt.startswith((" ", "\t")):
                    block.append(nxt.strip())
                    i += 1
                else:
                    break
            fields[key] = "\n".join(block).strip()
            continue
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        fields[key] = val
        i += 1

    extra = sorted(set(fields) - ALLOWED_FM_KEYS)
    if extra:
        return None, body, f"disallowed frontmatter key(s): {', '.join(extra)}"
    missing = sorted(ALLOWED_FM_KEYS - set(fields))
    if missing:
        return None, body, f"missing required frontmatter key(s): {', '.join(missing)}"
    return fields, body, None


def iter_files(base_dir: str) -> list[str]:
    """Yield sorted file paths beneath `base_dir` without following symlinks."""
    collected: list[str] = []
    if not os.path.isdir(base_dir):
        return collected
    for cur_root, dirs, files in sorted(os.walk(base_dir, followlinks=False)):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for fname in sorted(files):
            collected.append(os.path.join(cur_root, fname))
    return collected


def read_text_safe(path: str) -> str | None:
    """Read UTF-8 text if readable, else return None."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (UnicodeDecodeError, OSError):
        return None


def check_planning(root: str) -> list[str]:
    """Verify `.planning/README.md` 1:1 stateless parity and enforce no `archive/`."""
    errors: list[str] = []
    pdir = os.path.join(root, ".planning")
    index_path = os.path.join(pdir, "README.md")
    if not os.path.isfile(index_path):
        errors.append("MISSING FILE: .planning/README.md")
        return errors

    if os.path.exists(os.path.join(pdir, "archive")):
        errors.append("FORBIDDEN ARCHIVE: .planning/archive/ disabled in this repository")

    plans: dict[str, str] = {}
    for fname in sorted(os.listdir(pdir)):
        if fname == "README.md":
            continue
        full = os.path.join(pdir, fname)
        if not os.path.isfile(full):
            continue
        if PLAN_FILENAME_RE.match(fname):
            plans[fname] = full
        elif CANDIDATE_PLAN_RE.match(fname):
            errors.append(f"MALFORMED PLAN FILENAME: {fname} in .planning/ (expected P<NN>-<slug>.md)")

    index_text = read_text_safe(index_path)
    if index_text is None:
        errors.append("UNREADABLE FILE: .planning/README.md")
        return errors

    counts: dict[str, int] = {}
    for fname in PLAN_INDEX_LINK_RE.findall(index_text):
        counts[fname] = counts.get(fname, 0) + 1

    for fname in sorted(plans):
        if fname not in counts:
            errors.append(f"MISSING FROM INDEX: {fname} missing from .planning/README.md")
    for fname, count in sorted(counts.items()):
        if fname not in plans:
            errors.append(f"STALE INDEX ENTRY: .planning/README.md references missing {fname}")
        if count > 1:
            errors.append(f"DUPLICATE INDEX ENTRY: {fname} appears {count} times in .planning/README.md")
    for arc in PLAN_ARCHIVE_LINK_RE.findall(index_text):
        errors.append(f"FORBIDDEN ARCHIVE ENTRY: .planning/README.md links to {arc}")

    for fname, path in sorted(plans.items()):
        ptext = read_text_safe(path)
        if ptext is None:
            errors.append(f"UNREADABLE FILE: .planning/{fname}")
            continue
        for lineno, raw in enumerate(ptext.splitlines(), 1):
            if PLAN_STATUS_LINE_RE.match(raw):
                errors.append(f"FORBIDDEN STATUS METADATA: .planning/{fname}:{lineno}: {raw.strip()}")
    return errors


def verify_skill(root: str, run_tests: bool = True) -> tuple[int, list[str]]:
    """Run all deterministic skill, reference, shim, and hygiene checks; return `(exit_code, errors)`."""
    root = os.path.abspath(root)
    errors: list[str] = []

    skill_dir = os.path.join(root, "skills", "from-scratch")
    skill_md = os.path.join(skill_dir, "SKILL.md")
    product_fm: dict[str, str] | None = None

    # 1. Product SKILL.md frontmatter & budget
    if not os.path.isfile(skill_md):
        errors.append("MISSING FILE: skills/from-scratch/SKILL.md")
        skill_text = None
    else:
        skill_text = read_text_safe(skill_md)
        if skill_text is None:
            errors.append("UNREADABLE FILE: skills/from-scratch/SKILL.md")
        else:
            line_count = len(skill_text.splitlines())
            if line_count > MAX_SKILL_LINES:
                errors.append(
                    f"SIZE CAP EXCEEDED: skills/from-scratch/SKILL.md has {line_count} lines (max {MAX_SKILL_LINES})"
                )
            fields, body, fm_err = parse_frontmatter(skill_text)
            if fm_err or fields is None:
                errors.append(f"FRONTMATTER ERROR: skills/from-scratch/SKILL.md: {fm_err}")
            else:
                if fields["name"] != "from-scratch":
                    errors.append(f"NAME MISMATCH: skills/from-scratch/SKILL.md name={fields['name']!r}")
                if "Use when " not in normalize_ws(fields["description"]):
                    errors.append("TRIGGER FORMAT: skills/from-scratch/SKILL.md missing 'Use when '")
                product_fm = fields

            # 2. Progressive reference integrity
            linked_refs = set(REF_LINK_RE.findall(body))
            refs_dir = os.path.join(skill_dir, "references")
            disk_refs = set()
            if os.path.isdir(refs_dir):
                disk_refs = {
                    f
                    for f in os.listdir(refs_dir)
                    if f.endswith(".md") and os.path.isfile(os.path.join(refs_dir, f))
                }
            for rname in sorted(linked_refs):
                rpath = os.path.join(refs_dir, rname)
                if not os.path.isfile(rpath):
                    errors.append(f"BROKEN REFERENCE: skills/from-scratch/references/{rname} missing")
                    continue
                rtext = read_text_safe(rpath)
                if not rtext or not rtext.strip():
                    errors.append(f"EMPTY REFERENCE: skills/from-scratch/references/{rname}")
                else:
                    rcount = len(rtext.splitlines())
                    if rcount > MAX_REF_LINES:
                        errors.append(
                            f"REF SIZE CAP EXCEEDED: skills/from-scratch/references/{rname} has {rcount} lines (max {MAX_REF_LINES})"
                        )
            for orphan in sorted(disk_refs - linked_refs):
                errors.append(f"ORPHAN REFERENCE: skills/from-scratch/references/{orphan} not linked from SKILL.md")

    # 3. Method-agnosticism & hygiene guard across skills/ and .agents/
    for area in ("skills", ".agents"):
        area_dir = os.path.join(root, area)
        for fpath in iter_files(area_dir):
            rel = os.path.relpath(fpath, root).replace(os.sep, "/")
            content = read_text_safe(fpath)
            if content is None:
                continue
            for token in FORBIDDEN_SKILL_TOKENS:
                if token in content:
                    errors.append(f"SKILL HYGIENE LEAK: {rel} contains forbidden {token!r}")

    # 4. Root doc hygiene & AGENTS.md line cap
    agents_path = os.path.join(root, "AGENTS.md")
    if os.path.isfile(agents_path):
        atext = read_text_safe(agents_path)
        if atext is not None:
            acount = len(atext.splitlines())
            if acount > MAX_AGENTS_LINES:
                errors.append(f"AGENTS BUDGET EXCEEDED: AGENTS.md has {acount} lines (max {MAX_AGENTS_LINES})")

    doc_paths = [os.path.join(root, "README.md"), agents_path] + iter_files(os.path.join(root, "docs"))
    for dpath in doc_paths:
        if not os.path.isfile(dpath):
            continue
        rel = os.path.relpath(dpath, root).replace(os.sep, "/")
        dtext = read_text_safe(dpath)
        if dtext is None:
            continue
        for token in FORBIDDEN_DOC_TOKENS:
            if token in dtext:
                errors.append(f"DOC HYGIENE LEAK: {rel} contains forbidden {token!r}")

    # 5. .agents/ zero-symlink & shim parity
    agents_root = os.path.join(root, ".agents")
    if os.path.exists(agents_root):
        for cur_root, dirs, files in os.walk(agents_root, followlinks=False):
            for entry in sorted(dirs) + sorted(files):
                epath = os.path.join(cur_root, entry)
                if os.path.islink(epath):
                    rel = os.path.relpath(epath, root).replace(os.sep, "/")
                    errors.append(f"FORBIDDEN SYMLINK: {rel}")

    shim_md = os.path.join(agents_root, "skills", "from-scratch", "SKILL.md")
    if not os.path.isfile(shim_md):
        errors.append("MISSING SHIM: .agents/skills/from-scratch/SKILL.md")
    else:
        stext = read_text_safe(shim_md)
        if stext is None:
            errors.append("UNREADABLE SHIM: .agents/skills/from-scratch/SKILL.md")
        else:
            sfields, sbody, fm_err = parse_frontmatter(stext)
            if fm_err or sfields is None:
                errors.append(f"SHIM FRONTMATTER ERROR: .agents/skills/from-scratch/SKILL.md: {fm_err}")
            elif product_fm is not None:
                if sfields["name"] != product_fm["name"]:
                    errors.append("SHIM PARITY: name differs from skills/from-scratch/SKILL.md")
                if normalize_ws(sfields["description"]) != normalize_ws(product_fm["description"]):
                    errors.append("SHIM PARITY: description differs from skills/from-scratch/SKILL.md")
            expected_link = "../../../skills/from-scratch/SKILL.md"
            if expected_link not in sbody:
                errors.append(f"SHIM TARGET: .agents/skills/from-scratch/SKILL.md missing link to {expected_link}")

    # 6. .planning/ 1:1 stateless parity (no archive/)
    errors.extend(check_planning(root))

    # 7. Offline unittest suites
    if run_tests:
        tests_dir = os.path.join(root, "tests")
        if os.path.isdir(tests_dir):
            cp = subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "discover", "-s", tests_dir, "-p", "test_*.py", "-v"],
                capture_output=True,
                text=True,
                check=False,
            )
            if cp.returncode != 0:
                detail = (cp.stdout + "\n" + cp.stderr).strip()
                errors.append(f"UNIT TEST SUITE FAILED:\n{detail}")

    return (1 if errors else 0), errors


def main(argv=None) -> int:
    """CLI entrypoint for `verify_skill.py`."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="repository root (default: current directory)")
    ap.add_argument("--no-tests", action="store_true", help="skip unittest discovery")
    args = ap.parse_args(argv)

    rc, errors = verify_skill(os.path.abspath(args.root), run_tests=not args.no_tests)
    if rc == 0:
        print(f"OK: skill verification passed in {os.path.abspath(args.root)}")
        return 0
    print(f"FAIL: {len(errors)} verification error(s):")
    for err in errors:
        print(f"  - {err}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
