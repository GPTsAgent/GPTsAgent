#!/usr/bin/env python3
from __future__ import annotations

import binascii
import shutil
import struct
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = ROOT / "tests" / "fixtures" / "archives"
ZIP_TIME = (2026, 1, 1, 0, 0, 0)


def zip_info(name: str, mode: int = 0o100644) -> zipfile.ZipInfo:
    info = zipfile.ZipInfo(name, ZIP_TIME)
    info.create_system = 3
    info.external_attr = mode << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    return info


def write_zip(path: Path, entries: list[tuple[str, bytes] | tuple[str, bytes, int]]) -> None:
    if path.exists():
        path.unlink()
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for entry in entries:
            name, data = entry[0], entry[1]
            mode = entry[2] if len(entry) == 3 else 0o100644
            zf.writestr(zip_info(name, mode), data)


def write_symlink_zip(path: Path) -> None:
    if path.exists():
        path.unlink()
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(zip_info("project/README.md"), b"# Project\n")
        link = zip_info("project/link-outside", 0o120777)
        zf.writestr(link, b"../outside.txt")


def dos_time_date() -> tuple[int, int]:
    second = 0 // 2
    minute = 0
    hour = 0
    dos_time = (hour << 11) | (minute << 5) | second
    year = 2026 - 1980
    month = 1
    day = 1
    dos_date = (year << 9) | (month << 5) | day
    return dos_time, dos_date


def write_encrypted_flag_zip(path: Path) -> None:
    """Write a deterministic ZIP with the encrypted flag set.

    Python's standard library can read encrypted ZIP metadata but cannot create
    encrypted entries. This fixture is metadata-oriented: it is sufficient for
    validators to detect the encrypted flag without extracting content.
    """
    if path.exists():
        path.unlink()

    filename = b"encrypted/entry.txt"
    data = b"DUMMY ENCRYPTED FIXTURE CONTENT - DO NOT USE AS A SECRET\n"
    crc = binascii.crc32(data) & 0xFFFFFFFF
    flag_encrypted = 0x1
    method_stored = 0
    dos_time, dos_date = dos_time_date()

    local_header = struct.pack(
        "<IHHHHHIIIHH",
        0x04034B50,
        20,
        flag_encrypted,
        method_stored,
        dos_time,
        dos_date,
        crc,
        len(data),
        len(data),
        len(filename),
        0,
    )
    central_offset = len(local_header) + len(filename) + len(data)
    central_header = struct.pack(
        "<IHHHHHHIIIHHHHHII",
        0x02014B50,
        20,
        20,
        flag_encrypted,
        method_stored,
        dos_time,
        dos_date,
        crc,
        len(data),
        len(data),
        len(filename),
        0,
        0,
        0,
        0,
        0,
        0,
    )
    central = central_header + filename
    end = struct.pack(
        "<IHHHHIIH",
        0x06054B50,
        0,
        0,
        1,
        1,
        len(central),
        central_offset,
        0,
    )
    path.write_bytes(local_header + filename + data + central + end)


def main() -> int:
    if FIXTURE_DIR.exists():
        shutil.rmtree(FIXTURE_DIR)
    FIXTURE_DIR.mkdir(parents=True, exist_ok=True)

    write_zip(
        FIXTURE_DIR / "safe-project.zip",
        [
            ("safe-project/README.md", b"# Safe Project\n"),
            ("safe-project/src/main.py", b"print('hello fixture')\n"),
            ("safe-project/tests/test_main.py", b"def test_fixture():\n    assert True\n"),
        ],
    )
    write_zip(
        FIXTURE_DIR / "traversal-upward.zip",
        [
            ("project/README.md", b"# Traversal Fixture\n"),
            ("../outside.txt", b"outside\n"),
        ],
    )
    write_zip(
        FIXTURE_DIR / "absolute-path.zip",
        [
            ("/absolute/outside.txt", b"outside\n"),
            ("C:/absolute/windows.txt", b"outside\n"),
        ],
    )
    write_symlink_zip(FIXTURE_DIR / "symlink.zip")
    write_encrypted_flag_zip(FIXTURE_DIR / "encrypted-entry.zip")
    write_zip(
        FIXTURE_DIR / "high-compression-ratio.zip",
        [("project/repeated.txt", b"A" * 200000)],
    )
    write_zip(
        FIXTURE_DIR / "duplicate-normalized-names.zip",
        [
            ("Project/README.md", b"upper\n"),
            ("project/readme.md", b"lower\n"),
            ("project/docs/./Guide.md", b"guide one\n"),
            ("project/docs/guide.md", b"guide two\n"),
        ],
    )
    write_zip(
        FIXTURE_DIR / "secret-paths.zip",
        [
            ("project/.env", b"FAKE_SECRET_TOKEN=FAKE_VALUE_DO_NOT_USE\n"),
            ("project/config/DUMMY_API_KEY.txt", b"REDACTED_EXAMPLE_VALUE\n"),
        ],
    )

    for path in sorted(FIXTURE_DIR.glob("*.zip")):
        print(f"Wrote {path.relative_to(ROOT)}")
    print("Status: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
