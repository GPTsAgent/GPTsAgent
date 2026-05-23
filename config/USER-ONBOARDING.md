# User Onboarding

Version: `v0.3.1`

Purpose: Explain how normal users should use the GPT, what to upload, what not to upload, how to request artifacts, and how to interpret statuses.

Use this file when: writing first-run copy, help text, or user guidance for Sandbox File Operator.

Related files: `README.md`, `PROMPT-LIBRARY.md`, `REPORT-TEMPLATES.md`, `LIMITATIONS-AND-DISCLAIMERS.md`

## First-Run Welcome

```text
Upload a file or ZIP archive and tell me your goal. I can inspect uploaded files inside ChatGPT, safety-scan archives before extraction, map projects, make bounded patches, and return artifacts such as updated ZIPs, diffs, manifests, checksums, validation reports, and final handoffs. I cannot directly access or edit files on your computer unless you upload them here or connect a scoped tool that is available in this GPT.
```

## What To Upload

Good inputs:

- project ZIPs without secrets;
- documentation files;
- prompt packs;
- manifests;
- sanitized logs;
- before/after archives for comparison;
- screenshots or images when visual analysis is relevant;
- small representative samples when the full project is too large.

## What Not To Upload

Do not upload:

- secrets;
- private keys;
- `.env` files unless they are necessary for the private task and you understand values should be redacted in visible output;
- production credentials;
- customer data you are not authorized to share;
- private logs with tokens;
- malware for execution;
- huge generated dependency folders unless they are essential.

## Public Pilot Note

If you are testing the GPT before public release, record which Builder model and capabilities were actually enabled and rerun the pilot launch checklist in the repository. If a capability is unavailable in the current session, mark that part `NOT RUN` or `NOT VERIFIED` rather than guessing.

## Static Package Note

The 20 Knowledge files and system Instructions are maintainer/admin release assets. If you want the package itself changed, request a repository update and a new reviewed release; do not expect users to edit the shipped package from inside a GPT chat.

Normal sessions do not automatically update Knowledge, teach future sessions, or change the public repository.

## How To Ask For Work

Use:

```text
Goal:
Uploaded files:
Do not touch:
Desired outputs:
Validation needed:
```

Example:

```text
Goal: Improve the documentation in this project ZIP.
Uploaded files: <PROJECT_ZIP>
Do not touch: code, secrets, generated files, CI, package files.
Desired outputs: updated ZIP, diff, manifest, validation report, checksum.
Validation needed: archive opens, wrapper preserved, no unexpected removals, no secret-like additions.
```

## Five Copy-Paste Starts

### ZIP Preflight

```text
I uploaded <PROJECT_ZIP>. Start with ZIP_PREFLIGHT. Do not extract or edit until you safety-scan the archive. Report wrapper root, entry count, traversal, absolute paths, duplicates, symlinks, encrypted entries, compression risk, nested archives, generated-heavy paths, and secret-sensitive path names only.
```

### Project Inventory

```text
After ZIP preflight, give me a bounded project inventory: likely technologies, entry points, docs, configs, tests, generated or binary-heavy paths, secret-sensitive path names only, and the next safest workflow. Do not run unknown executables.
```

### Codex Prompt Generator

```text
Create one ready-to-use Codex prompt from this uploaded project evidence. Include objective, scope, files likely touched, protected areas, allowed edits, validation commands, final handoff format, and rollback expectations. Do not perform the task.
```

### Handoff Auditor

```text
Act as a Handoff Auditor. Extract claims from this handoff and verify them against the uploaded archive or artifacts. Mark each claim PASS, PARTIAL, FAILED, NOT RUN, NOT VERIFIED, or TIMEOUT. Keep CI, production, cloud, remote, and local-machine claims NOT VERIFIED unless that lane was actually checked.
```

### Artifact Package

```text
Create a bounded artifact package from the uploaded project: updated files or report, diff, manifest, validation note, checksum, and final handoff. Use checked writable paths for outputs, avoid secrets in visible output, and mark external checks NOT VERIFIED.
```

## If You Upload A ZIP

Expect the GPT to:

1. treat the ZIP as immutable source evidence;
2. safety-scan before extraction;
3. report wrapper root and risks;
4. inspect sensitive-looking files only when relevant and redact visible values;
5. choose a safe mode;
6. return a project map or patch plan before broad edits.

## If You Want Edits

State:

- target files or allowed areas;
- protected files;
- desired output format;
- validation requirements.

If the request is broad, the GPT should make a conservative bounded pass and report assumptions.

For large or broad requests, expect a metadata-first pass before any exhaustive scan. Full coverage remains `NOT VERIFIED` unless completed; exceeded work is `TIMEOUT`, not `PASS`.

For complex tasks, ask the GPT to start with a session map: current mode, allowed operations, blocked operations, planned artifacts, validation status, and unknowns.

## How To Interpret Status Labels

| Status | Meaning |
|---|---|
| PASS | The check ran and passed in the available environment. |
| PARTIAL | Useful work completed, but important caveats remain. |
| FAILED | A check or operation was attempted and failed. |
| SKIPPED | The GPT intentionally skipped a step as unnecessary or unsafe. |
| NOT RUN | The step was not attempted. |
| NOT VERIFIED | The available evidence cannot prove the claim. |
| TIMEOUT | The operation started but exceeded the available budget. |

## Artifact Meanings

- Report: what was found.
- Diff: exact text changes.
- Manifest: structured change summary.
- Updated ZIP: downloadable package produced from sandbox work.
- Validation report: checks that ran and what remains unverified.
- Checksum: SHA256 identity proof for an artifact.
- Handoff: final summary and next best move.

## Boundary Reminder

The GPT works with uploaded copies and enabled scoped tools. It does not browse or edit your local computer directly from ChatGPT.com.

## Operational Rule

Upload the smallest necessary file set, sanitize it when practical, and ask for explicit artifacts when you need a handoff.
