#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LEDGER = ROOT / "_evidence" / "evidence-ledger.jsonl"
REQUIRED_FIELDS = {
    "event_id",
    "run_id",
    "timestamp",
    "actor",
    "mode",
    "operation",
    "input_refs",
    "output_refs",
    "status",
    "evidence_text",
    "sensitivity",
    "hashes",
}
STATUS_LABELS = {"PASS", "PARTIAL", "FAILED", "SKIPPED", "NOT RUN", "NOT VERIFIED", "TIMEOUT"}
SENSITIVITY = {"public", "private", "redacted", "mixed"}


def load_event(args: argparse.Namespace) -> dict[str, Any]:
    if args.event_json:
        event = json.loads(args.event_json)
    elif args.event_file:
        event = json.loads(Path(args.event_file).read_text(encoding="utf-8"))
    else:
        raise ValueError("append requires --event-json or --event-file")
    if not isinstance(event, dict):
        raise ValueError("event must be a JSON object")
    return event


def validate_event(event: dict[str, Any], label: str = "event") -> list[str]:
    errors: list[str] = []
    missing = sorted(REQUIRED_FIELDS.difference(event))
    if missing:
        errors.append(f"{label}: missing fields {', '.join(missing)}")
    if event.get("status") not in STATUS_LABELS:
        errors.append(f"{label}: invalid status {event.get('status')!r}")
    if event.get("sensitivity") not in SENSITIVITY:
        errors.append(f"{label}: invalid sensitivity {event.get('sensitivity')!r}")
    for field in ("input_refs", "output_refs"):
        value = event.get(field)
        if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
            errors.append(f"{label}: {field} must be a string list")
    if not isinstance(event.get("hashes"), dict):
        errors.append(f"{label}: hashes must be an object")
    for field in ("event_id", "run_id", "timestamp", "actor", "mode", "operation", "evidence_text"):
        if field in event and (not isinstance(event[field], str) or not event[field].strip()):
            errors.append(f"{label}: {field} must be a non-empty string")
    return errors


def append_event(ledger: Path, event: dict[str, Any], dry_run: bool = False) -> int:
    errors = validate_event(event)
    if errors:
        for error in errors:
            print(f"FAILED: {error}")
        print("Status: FAILED")
        return 1
    if dry_run:
        print("PASS: event validates; dry run did not write ledger")
        print("Status: PASS")
        return 0
    ledger.parent.mkdir(parents=True, exist_ok=True)
    with ledger.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, sort_keys=True, separators=(",", ":")) + "\n")
    print(f"PASS: appended event to {ledger.relative_to(ROOT)}")
    print("Status: PASS")
    return 0


def validate_ledger(ledger: Path) -> int:
    if not ledger.exists():
        print(f"NOT RUN: {ledger.relative_to(ROOT)} does not exist")
        print("Status: PASS")
        return 0
    errors: list[str] = []
    count = 0
    for line_no, line in enumerate(ledger.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            errors.append(f"{ledger.relative_to(ROOT)}:{line_no}: blank line")
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{ledger.relative_to(ROOT)}:{line_no}: invalid JSON: {exc}")
            continue
        if not isinstance(event, dict):
            errors.append(f"{ledger.relative_to(ROOT)}:{line_no}: event must be an object")
            continue
        errors.extend(validate_event(event, f"{ledger.relative_to(ROOT)}:{line_no}"))
        count += 1
    if errors:
        for error in errors[:40]:
            print(f"FAILED: {error}")
        if len(errors) > 40:
            print(f"FAILED: ... {len(errors) - 40} more")
        print("Status: FAILED")
        return 1
    print(f"PASS: validated {count} event(s) in {ledger.relative_to(ROOT)}")
    print("Status: PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Append or validate local GPTsAgent EvidenceEvent JSONL.")
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER, help="Ledger path, default _evidence/evidence-ledger.jsonl")
    sub = parser.add_subparsers(dest="command", required=True)

    append_parser = sub.add_parser("append", help="Append one EvidenceEvent.")
    append_parser.add_argument("--event-json", help="EvidenceEvent JSON object.")
    append_parser.add_argument("--event-file", help="Path to an EvidenceEvent JSON file.")
    append_parser.add_argument("--dry-run", action="store_true", help="Validate without writing.")

    sub.add_parser("validate", help="Validate a local ledger JSONL file.")
    args = parser.parse_args()

    ledger = args.ledger if args.ledger.is_absolute() else ROOT / args.ledger
    try:
        if args.command == "append":
            return append_event(ledger, load_event(args), dry_run=args.dry_run)
        if args.command == "validate":
            return validate_ledger(ledger)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAILED: {exc}")
        print("Status: FAILED")
        return 1
    raise AssertionError("unreachable")


if __name__ == "__main__":
    raise SystemExit(main())
