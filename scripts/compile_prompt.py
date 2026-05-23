#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FRAGMENTS = ROOT / "prompt_fragments"
MANIFEST = FRAGMENTS / "manifest.json"
CURRENT = ROOT / "instructions" / "SYSTEM-INSTRUCTIONS.txt"


def load_manifest() -> dict:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("prompt fragment manifest must be an object")
    return data


def compile_text(manifest: dict) -> str:
    chunks: list[str] = []
    for name in manifest.get("fragments", []):
        if not isinstance(name, str):
            raise ValueError("fragment names must be strings")
        path = FRAGMENTS / name
        if not path.exists():
            raise FileNotFoundError(path)
        chunks.append(path.read_text(encoding="utf-8").rstrip())
    return "\n\n".join(chunks).rstrip() + "\n"


def lint(text: str, manifest: dict, compare_current: bool = False) -> list[str]:
    errors: list[str] = []
    budget = int(manifest.get("char_budget", 8000))
    if len(text) > budget:
        errors.append(f"compiled prompt is {len(text)} chars; budget is {budget}")
    for concept in manifest.get("required_concepts", []):
        if not isinstance(concept, str) or concept not in text:
            errors.append(f"missing required concept: {concept!r}")
    if compare_current and CURRENT.exists() and CURRENT.read_text(encoding="utf-8") != text:
        errors.append("compiled prompt differs from instructions/SYSTEM-INSTRUCTIONS.txt")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Experimental GPTsAgent prompt fragment compiler.")
    parser.add_argument("--check", action="store_true", help="Compile and run budget/semantic lint only.")
    parser.add_argument("--write", action="store_true", help="Write the compiled output path from the manifest.")
    parser.add_argument("--compare-current", action="store_true", help="Also require compiled output to match current extracted instructions.")
    args = parser.parse_args()

    try:
        manifest = load_manifest()
        text = compile_text(manifest)
        errors = lint(text, manifest, compare_current=args.compare_current)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAILED: {exc}")
        print("Status: FAILED")
        return 1

    if errors:
        for error in errors:
            print(f"FAILED: {error}")
        print("Status: FAILED")
        return 1

    if args.write:
        output = Path(str(manifest.get("output_path", "instructions/SYSTEM-INSTRUCTIONS.compiled.txt")))
        output = output if output.is_absolute() else ROOT / output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8")
        print(f"Wrote {output.relative_to(ROOT)}")

    if args.check or not args.write:
        print(f"PASS: compiled prompt is {len(text)} chars")
    print("Status: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
