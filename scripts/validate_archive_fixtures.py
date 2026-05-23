#!/usr/bin/env python3
from __future__ import annotations

import posixpath
import re
import stat
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = ROOT / "tests" / "fixtures" / "archives"
HIGH_COMPRESSION_RATIO = 100.0
HIGH_COMPRESSION_MIN_SIZE = 10000
SECRET_PATH_RE = re.compile(r"(^|/)(\.env(?:\.|/|$)|.*(?:secret|private|confidential|credential|token|key|password).*)", re.I)
DRIVE_RE = re.compile(r"^[A-Za-z]:/")

EXPECTED = {
    "safe-project.zip": set(),
    "traversal-upward.zip": {"traversal"},
    "absolute-path.zip": {"absolute_path"},
    "symlink.zip": {"symlink"},
    "encrypted-entry.zip": {"encrypted"},
    "high-compression-ratio.zip": {"high_compression_ratio"},
    "duplicate-normalized-names.zip": {"duplicate_normalized_name"},
    "secret-paths.zip": {"secret_path"},
}


def normalized_name(name: str) -> str:
    return posixpath.normpath(name.replace("\\", "/")).lstrip("./")


def analyze(path: Path) -> set[str]:
    flags: set[str] = set()
    seen: dict[str, str] = {}
    with zipfile.ZipFile(path) as zf:
        for info in zf.infolist():
            name = info.filename.replace("\\", "/")
            normalized = normalized_name(name)
            raw_parts = [part for part in name.split("/") if part]
            parts = [part for part in normalized.split("/") if part]

            if name.startswith("/") or DRIVE_RE.match(name):
                flags.add("absolute_path")
            if any(part == ".." for part in raw_parts):
                flags.add("traversal")
            key = normalized.lower()
            if key in seen and seen[key] != info.filename:
                flags.add("duplicate_normalized_name")
            seen[key] = info.filename
            mode = (info.external_attr >> 16) & 0xFFFF
            if stat.S_ISLNK(mode):
                flags.add("symlink")
            if info.flag_bits & 0x1:
                flags.add("encrypted")
            if info.compress_size > 0 and info.file_size >= HIGH_COMPRESSION_MIN_SIZE:
                ratio = info.file_size / info.compress_size
                if ratio >= HIGH_COMPRESSION_RATIO:
                    flags.add("high_compression_ratio")
            if SECRET_PATH_RE.search(normalized):
                flags.add("secret_path")
    return flags


def main() -> int:
    errors: list[str] = []
    if not FIXTURE_DIR.exists():
        print(f"FAILED: {FIXTURE_DIR.relative_to(ROOT)} does not exist")
        return 1

    print("# GPTsAgent Archive Fixture Validation")
    for name, expected in EXPECTED.items():
        path = FIXTURE_DIR / name
        if not path.exists():
            errors.append(f"{name}: missing")
            continue
        try:
            flags = analyze(path)
        except zipfile.BadZipFile as exc:
            errors.append(f"{name}: invalid ZIP: {exc}")
            continue
        missing = expected.difference(flags)
        unexpected = flags.difference(expected)
        if missing or unexpected:
            errors.append(
                f"{name}: expected {sorted(expected)}, observed {sorted(flags)}"
            )
            continue
        status = "PASS" if not flags else "PASS unsafe fixture detected"
        detail = "safe" if not flags else ", ".join(sorted(flags))
        print(f"{status}: {name} - {detail}")

    extra = sorted(path.name for path in FIXTURE_DIR.glob("*.zip") if path.name not in EXPECTED)
    if extra:
        errors.append(f"unexpected fixture ZIPs: {', '.join(extra)}")

    if errors:
        for error in errors:
            print(f"FAILED: {error}")
        print("Status: FAILED")
        return 1

    print("Status: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
