#!/usr/bin/env python3
"""Generate candidate emails for distributor/contact background research.

Usage:
  python generate_email_candidates.py --domain example-distribution.com --name "Alex Morgan" \
    --known alex@example.com sam@example.com
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter


def clean_token(value: str) -> str:
    return re.sub(r"[^a-z]", "", value.lower())


def split_name(name: str) -> tuple[str, str]:
    parts = [clean_token(p) for p in re.split(r"\s+", name.strip()) if clean_token(p)]
    if len(parts) < 2:
        raise ValueError(f"Name must include at least first and last name: {name!r}")
    return parts[0], parts[-1]


def detect_patterns(known_emails: list[str], domain: str) -> list[str]:
    # Pattern detection is conservative because known names are usually not
    # available. Prefer exact local-part shapes that can be reused.
    locals_ = []
    suffix = "@" + domain.lower()
    for email in known_emails:
        email = email.strip().lower()
        if email.endswith(suffix):
            locals_.append(email[: -len(suffix)])
    patterns = []
    if any(re.fullmatch(r"[a-z]+[a-z]+", local) for local in locals_):
        patterns.append("firstlast")
    if any("." in local for local in locals_):
        patterns.append("first.last")
    if any(re.fullmatch(r"[a-z][a-z]+", local) for local in locals_):
        patterns.append("flast")
    counts = Counter(patterns)
    ordered = [p for p, _ in counts.most_common()]
    for fallback in ["firstlast", "first.last", "flast", "f.last", "first", "last"]:
        if fallback not in ordered:
            ordered.append(fallback)
    return ordered


def render(pattern: str, first: str, last: str, domain: str) -> str:
    values = {
        "firstlast": f"{first}{last}",
        "first.last": f"{first}.{last}",
        "flast": f"{first[0]}{last}",
        "f.last": f"{first[0]}.{last}",
        "first": first,
        "last": last,
    }
    return values[pattern] + "@" + domain


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--domain", required=True)
    parser.add_argument("--name", action="append", required=True)
    parser.add_argument("--known", nargs="*", default=[])
    parser.add_argument("--out", help="Optional CSV output path")
    args = parser.parse_args()

    rows = []
    patterns = detect_patterns(args.known, args.domain)
    for name in args.name:
        first, last = split_name(name)
        for rank, pattern in enumerate(patterns, start=1):
            rows.append(
                {
                    "name": name,
                    "candidate_email": render(pattern, first, last, args.domain.lower()),
                    "pattern": pattern,
                    "rank": rank,
                    "validation_status": "Not verified",
                    "verifier_notes": "",
                }
            )

    output = open(args.out, "w", newline="", encoding="utf-8-sig") if args.out else sys.stdout
    try:
        writer = csv.DictWriter(output, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    finally:
        if args.out:
            output.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
