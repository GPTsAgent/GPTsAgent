# Archive Fixtures

Purpose: Define the deterministic ZIP fixture corpus used to test GPTsAgent archive preflight policy.

Use this file when: changing archive validation rules, updating fixture generation, or reviewing ZIP safety coverage.

Related files: `config/ZIP-SAFETY-POLICY.md`, `scripts/generate_archive_fixtures.py`, `scripts/validate_archive_fixtures.py`, `tests/fixtures/archives/`

## Scope

These fixtures test local metadata inspection only. They do not prove global archive safety, do not require extraction, and do not represent real user projects or secrets.

Run:

```bash
python3 scripts/generate_archive_fixtures.py
python3 scripts/validate_archive_fixtures.py
```

## Fixtures

| Fixture | Expected result |
|---|---|
| `safe-project.zip` | `PASS` as a simple wrapper-root project. |
| `traversal-upward.zip` | Detects `../` upward traversal and must fail closed. |
| `absolute-path.zip` | Detects absolute POSIX and drive-like paths. |
| `symlink.zip` | Detects symlink metadata without following the link. |
| `encrypted-entry.zip` | Detects the ZIP encrypted-entry flag. The generator writes a deterministic metadata fixture because Python's standard library cannot create real encrypted ZIP entries. |
| `high-compression-ratio.zip` | Detects zip-bomb-like high compression ratio. |
| `duplicate-normalized-names.zip` | Detects case/path-normalization collisions. |
| `secret-paths.zip` | Detects secret-looking paths with fake fixture values only. |

## Safety Rules

- Do not extract unsafe fixtures during validation.
- Inspect `ZipInfo` metadata and normalized paths.
- Keep fixture content deterministic.
- Use only obvious fake markers such as `FAKE_`, `DUMMY_`, and `REDACTED_`.
- Do not add real secrets, private paths, provider logs, or user data.

## Operational Rule

Archive fixtures are policy regression tests for this repository, not a promise that every arbitrary archive is safe after these checks.
