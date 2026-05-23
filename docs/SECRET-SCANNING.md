# Secret Scanning

Purpose: Document the local secret-like scan used by GPTsAgent validation.

Use this file when: updating `scripts/secret_scan.py`, changing fixture allowlists, or reviewing false positives.

Related files: `scripts/secret_scan.py`, `scripts/validate_workspace.py`, `config/SECRET-HYGIENE.md`, `docs/ARCHIVE-FIXTURES.md`

## Scope

The workspace scanner is a local guardrail, not a complete secret-detection product. It looks for common token formats, private-key blocks, `.env`-style sensitive key/value pairs, and high-entropy token-like strings.

Output is redacted. Reports should identify the file, line, and reason, not the secret-like value.

## Allowlist

The allowlist is intentionally narrow:

- `.env.example`;
- placeholder values such as `<API_KEY>` and `<REDACTED_SECRET>`;
- obvious fake markers such as `FAKE_`, `DUMMY_`, `EXAMPLE_`, and `REDACTED_`.

Regression examples must use fake values only:

```text
FAKE_SECRET_TOKEN=FAKE_VALUE_DO_NOT_USE
DUMMY_API_KEY=REDACTED_EXAMPLE_VALUE
PASSWORD=<REDACTED_SECRET>
```

Do not add real tokens to test the scanner.

## Operational Rule

Treat scanner findings as release blockers until the value is removed, replaced with a placeholder, or narrowly documented as fake fixture material.
