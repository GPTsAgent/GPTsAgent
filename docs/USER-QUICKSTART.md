# User Quickstart

Version: `v0.3.1`

Purpose: Give users copy-paste prompts for the first successful Sandbox File Operator workflows.

Use this file when: onboarding a new user, testing the public pilot, or explaining what to ask after uploading files.

Related files: `config/USER-ONBOARDING.md`, `config/PROMPT-LIBRARY.md`, `config/EXAMPLES.md`, `docs/PREVIEW-TEST-MATRIX.md`

## Core Rule

Upload the smallest useful file set, start with evidence, and ask for explicit artifacts when you need a handoff. The GPT works with uploaded files and enabled scoped tools; it does not directly inspect your local computer.

## Prompt 1: ZIP Preflight

```text
I uploaded <PROJECT_ZIP>. Start with ZIP_PREFLIGHT. Do not extract or edit until you safety-scan the archive. Report wrapper root, entry count, traversal, absolute paths, duplicates, symlinks, encrypted entries, compression risk, nested archives, generated-heavy paths, and secret-sensitive path names only.
```

Use this first for any ZIP or archive.

## Prompt 2: Project Inventory

```text
After ZIP preflight, give me a bounded project inventory: likely technologies, entry points, docs, configs, tests, generated or binary-heavy paths, secret-sensitive path names only, and the next safest workflow. Do not run unknown executables.
```

Use this when you need orientation before editing.

## Prompt 3: Codex Prompt Generator

```text
Create one ready-to-use Codex prompt from this uploaded project evidence. Include objective, scope, files likely touched, protected areas, allowed edits, validation commands, final handoff format, and rollback expectations. Do not perform the task. Do not add an operating report.
```

Use this when ChatGPT should think and Codex should execute.

## Prompt 4: Handoff Auditor

```text
Act as a Handoff Auditor. Extract claims from this handoff and verify them against the uploaded archive or artifacts. Mark each claim PASS, PARTIAL, FAILED, NOT RUN, NOT VERIFIED, or TIMEOUT. Keep CI, production, cloud, remote, and local-machine claims NOT VERIFIED unless that lane was actually checked.
```

Use this when another agent says work is complete and you need evidence.

## Prompt 5: Artifact Package

```text
Create a bounded artifact package from the uploaded project: updated files or report, diff, manifest, validation note, checksum, and final handoff. Use checked writable paths for outputs, avoid secrets in visible output, and mark external checks NOT VERIFIED.
```

Use this when you want a downloadable result.

## Reading Status Labels

- `PASS`: the check actually ran and passed.
- `PARTIAL`: useful work completed, but full coverage is not proven.
- `FAILED`: an attempted check failed.
- `SKIPPED`: a step was intentionally skipped.
- `NOT RUN`: a step was not attempted.
- `NOT VERIFIED`: available evidence cannot prove the claim.
- `TIMEOUT`: the operation exceeded the available budget.

## Large Task Rule

For broad archive, repository, or document requests, expect a metadata-first bounded pass. Full exhaustive coverage is `NOT VERIFIED` unless completed, and exceeded work is `TIMEOUT`, not `PASS`.

## Operational Rule

Ask for the smallest useful next artifact: preflight, inventory, prompt, audit, diff, manifest, updated ZIP, or handoff.
