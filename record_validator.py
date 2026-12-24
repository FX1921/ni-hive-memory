#!/usr/bin/env python3
"""record_validator — validate the front-matter head of a note record.

A small, dependency-free helper for tools that store notes as Markdown
files with a ``---`` front-matter head. It checks only the head itself:
required fields are present, enumerated fields use known values, and
timestamp fields parse as ISO 8601. It does not store, index, rank, or
interpret records — what you do with a valid record is up to you.

Usage:
    python3 record_validator.py path/to/record.md
    python3 record_validator.py --selftest
"""
from __future__ import annotations

import re
import sys
from datetime import datetime


# The five original write-rule elements: record ID, author, time written,
# project, and what was done (the body).
REQUIRED_FIELDS = ["id", "author", "event_at", "project"]

ENUM_FIELDS = {}

TIMESTAMP_FIELDS = ["event_at"]

# Obvious credential shapes that should never be written into a note body.
# This is a safety net, not a full secret scanner.
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def parse_head(text: str) -> dict:
    """Parse the ``--- ... ---`` front-matter head of a record.

    Returns a dict of string keys to string values, or an empty dict when
    the text has no front-matter head.
    """
    match = re.match(r"\s*---\n(.*?)\n---", text, re.S)
    if not match:
        return {}
    head = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            head[key.strip()] = value.strip()
    return head


def split_record(text: str) -> tuple[dict, str]:
    """Split record text into (head dict, body string)."""
    match = re.match(r"\s*---\n.*?\n---\n?", text, re.S)
    if not match:
        return {}, text
    return parse_head(text), text[match.end():]


def validate_head(head: dict, body: str = "") -> list[str]:
    """Return a list of validation problems (empty list means valid).

    Checks, in order: required fields present and non-empty, enumerated
    fields use known values, timestamp fields parse as ISO 8601, and the
    body contains no obvious credential value.
    """
    errors = []
    for field_name in REQUIRED_FIELDS:
        if not head.get(field_name):
            errors.append(f"missing required field: {field_name}")
    for field_name, allowed in ENUM_FIELDS.items():
        value = head.get(field_name)
        if value and value not in allowed:
            errors.append(f"bad {field_name}: {value}")
    for field_name in TIMESTAMP_FIELDS:
        value = head.get(field_name)
        if value:
            try:
                datetime.fromisoformat(value.replace("Z", "+00:00"))
            except ValueError:
                errors.append(f"{field_name} not ISO 8601: {value}")
    for pattern in SECRET_PATTERNS:
        if pattern.search(body):
            errors.append("possible secret value in body "
                          "(store a location reference, not the value)")
            break
    return errors


def validate_text(text: str) -> list[str]:
    """Validate a full record text (head + body)."""
    head, body = split_record(text)
    if not head:
        return ["missing front-matter head"]
    errors = validate_head(head, body)
    if not body.strip():
        errors.append("missing body: what was done")
    return errors


def _selftest() -> int:
    valid = (
        "---\n"
        "id: rec-20260101-001\n"
        "author: agent-a\n"
        "project: launch\n"
        "event_at: 2026-01-01T09:00+00:00\n"
        "---\n"
        "Ship the beta on Friday.\n"
    )
    cases = [
        ("valid record passes", validate_text(valid) == []),
        ("missing head rejected", validate_text("just a body") != []),
        ("missing field rejected",
         any("author" in e for e in
             validate_text(valid.replace("author: agent-a\n", "")))),
        ("missing project rejected",
         any("project" in e for e in
             validate_text(valid.replace("project: launch\n", "")))),
        ("bad timestamp rejected",
         any("event_at" in e for e in
             validate_text(valid.replace("2026-01-01T09:00+00:00", "last week")))),
        ("secret value rejected",
         any("secret" in e for e in
             validate_text(valid + "key sk-abcdefghijklmnopqrst\n"))),
    ]
    failures = [name for name, ok in cases if not ok]
    for name, ok in cases:
        print(("PASS " if ok else "FAIL ") + name)
    print("ALL PASS" if not failures else f"FAILURES: {failures}")
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return _selftest()
    paths = [a for a in argv if not a.startswith("-")]
    if not paths:
        print(__doc__)
        return 2
    status = 0
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            errors = validate_text(handle.read())
        if errors:
            status = 1
            for error in errors:
                print(f"{path}: {error}")
        else:
            print(f"{path}: OK")
    return status


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
