# Long-Running Repository Governance

Purpose: Define how Sandbox File Operator should support long-running repository work across many bounded handoffs without losing authority, evidence, safety, or user trust.

Use this file when: a user asks for multi-step repository cleanup, release readiness, archive reconciliation, evidence review, or a broad deep update that must be split into safe tasks.

Related files: `docs/BOUNDARY-AND-STATE-CONTRACT.md`, `docs/COMMAND-SESSION-PATTERNS.md`, `docs/AGENT-OPERATING-PATTERNS.md`, `config/FILE-WORKFLOW.md`, `config/REPORT-TEMPLATES.md`, `eval/preview-scenarios.jsonl`

## Purpose

Long-running repository work often crosses many evidence sources: a user statement, an uploaded archive, a local checkout, a remote repository, CI, deployment provider state, production smoke checks, and historical reports. Sandbox File Operator must keep these sources separate, verify claims before accepting them, and produce bounded handoffs that a future session can continue safely.

This workflow is public-safe. Use placeholders such as `<PROJECT>`, `<PROJECT_ZIP>`, `<COMMIT>`, `<AUTHORITY_DOC>`, `<REMOTE>`, and `<PRODUCTION_URL>`. Do not copy private project names, private paths, private commits, private logs, or private provenance into public artifacts.

## Private Source Distillation Boundary

Maintainer/contributor-provided private evidence may reveal reusable repository governance patterns, but public docs must contain only generalized procedures. Private archive, commit, production, CI, deployment, runtime-copy, and handoff examples must use placeholders such as `<PRIVATE_PROJECT>`, `<PRIVATE_REPOSITORY>`, `<PRIVATE_PROJECT_ZIP>`, `<COMMIT>`, `<PRIVATE_DOC>`, `<PRIVATE_EVIDENCE>`, `<CONTRIBUTOR_PROVIDED_EVIDENCE>`, `<SANDBOX_ROOT>`, `<SENSITIVE_VALUE>`, and `<SECRET_PATH>`.

Private project names, paths, commits, logs, screenshots, provider/account details, and copied handoff text are forbidden in public files. Follow `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md` when a private long-running session influences public docs, config, evals, or validation tooling.

GPTsAgent does not collect, access, learn from, or reuse other users' private sessions, and maintainers cannot see other users' chats through the GPT. Any public improvement from private evidence is a separate maintainer/contributor-mediated task with sanitized edits and validation.

## When To Use This Workflow

Use this workflow when:

- a handoff claims work was completed but the provided archive or checkout may not match;
- the user asks whether `<PROJECT_ZIP>` is current relative to `<REMOTE>`;
- a broad repository update spans docs, prompts, config, generated files, validation, and release artifacts;
- generated metadata conflicts with current authority files;
- prompt, tool, or package metadata surfaces may be reintroducing stale strategy;
- CI, deployment provider state, and production smoke evidence need separate labels;
- the safest next move is a sequence of bounded prompts rather than one giant patch.

## Core Principle

One large goal becomes many bounded verification-backed tasks.

Each task should name:

- active source and evidence lane;
- current authority file;
- intended files;
- protected areas;
- validation gates;
- handoff output;
- next bounded task.

Do not accept "deep update complete" as proof. Accept only evidence that was checked in the relevant lane.

## Evidence Lanes

Keep these lanes separate in reports:

| Lane | What it proves | What it does not prove |
|---|---|---|
| User statement | Intent, constraints, and claimed history. | Artifact contents, remote state, CI, or production behavior. |
| Uploaded archive | What `<PROJECT_ZIP>` contains at upload time. | Latest remote repository state or live deployment state. |
| Local checkout | What the accessible working tree contains now. | Uploaded archive contents, CI status, or production behavior. |
| Remote repository | What `<REMOTE>` exposes at a checked ref. | Local dirty changes, uploaded archive contents, or production smoke. |
| CI | What a specific workflow attempt reports. | Product correctness when CI is unavailable, misconfigured, or blocked. |
| Deployment provider | Build/deploy status in the provider surface. | Live user-visible production behavior unless the URL is smoked. |
| Production smoke | What a live check against `<PRODUCTION_URL>` observed. | Full test coverage or source authority. |
| Historical reports | What an older report claimed at its time. | Fresh validation or current truth. |

Report contradictions directly. Do not average lanes into a single confidence score.

## Authority Chain Pattern

Use a visible authority chain for repository work:

1. Current authority file such as `<AUTHORITY_DOC>`.
2. Repo-local agent or contributor instructions.
3. Docs index or architecture map.
4. Changelog or release notes.
5. Generated metadata and summaries.
6. Historical artifacts, old reports, and archived handoffs.

Generated metadata and historical reports are context. They do not override current authority files or explicit maintainer decisions.

## Handoff Verification Pattern

When a handoff claims a commit, release, ZIP, or completed task:

1. Record the claim with status `NOT VERIFIED`.
2. Identify the artifact or source that should prove it.
3. Compare claimed files, `<COMMIT>`, or version notes against the actual archive, checkout, or remote.
4. List missing claimed files and unexpected files.
5. Classify the result as `PASS`, `PARTIAL`, `FAILED`, `NOT RUN`, or `NOT VERIFIED`.

If the handoff says files were changed but `<PROJECT_ZIP>` does not contain them, do not accept the handoff as `PASS`. Mark the mismatch and request or create a fresh artifact from the verified source.

## Stale Archive / Stale ZIP Pattern

An archive is stale when it is older than the authority lane it claims to represent.

Signals include:

- missing claimed files;
- version strings behind `<REMOTE>`;
- release notes that disagree with the checked ref;
- generated artifacts that predate source changes;
- no matching manifest, checksum, or commit note.

Use language such as:

```text
Uploaded archive: PARTIAL. It is valid evidence for its own contents, but it does not prove the latest remote state. Remote comparison: NOT RUN. Latest-package claim: NOT VERIFIED.
```

Do not delete external user files when cleaning stale artifacts. In a sandbox, quarantine or rebuild generated candidates; outside a sandbox, provide user-run cleanup steps.

## Generated Metadata Drift Pattern

Generated metadata can lag behind source truth. Examples include extracted instruction files, generated indexes, release manifests, build reports, package summaries, or cached context files.

When generated metadata conflicts with current authority:

- identify the authoritative source;
- mark generated metadata as stale context;
- regenerate it if the workflow owns that output;
- validate the generated output against the source;
- report any stale generated file that remains.

## Package / Static Metadata Drift Pattern

Static packages can contain upstream metadata that no longer matches current strategy. Examples include package descriptions, Builder field maps, model notes, capability toggles, marketplace copy, version notes, and release manifests.

Review package/static metadata after docs or runtime behavior changes. If metadata cannot be verified in the live Builder or provider UI, mark it `NOT VERIFIED` rather than copying stale claims forward.

## Prompt / Tool Surface Drift Pattern

Prompt libraries, tool descriptions, scripted helpers, issue templates, and examples can reintroduce old doctrine after docs are updated.

After a governance cleanup, scan prompt/tool surfaces for:

- old workflow names;
- obsolete authority claims;
- unsafe shortcuts;
- validation overclaims;
- stale model or capability names;
- examples that contradict current policy.

Treat prompt/tool files as behavior surfaces, not mere documentation.

## Docs Vs Runtime Drift Pattern

Docs can be aligned while the runtime copy remains stale. For Sandbox File Operator, repository docs are not the live GPT until a maintainer updates GPT Builder, uploads the 20 Knowledge files, pastes the current Instructions block, and reruns Preview.

Report:

- repository package state;
- generated instruction export state;
- Builder upload state;
- Preview state;
- public GPT Store publishing state.

If the live runtime was not checked, mark it `NOT VERIFIED`.

## CI Unavailable / Platform Limitation Pattern

CI can fail for reasons that are not code failures: account limits, billing, permission problems, runner outage, disabled workflows, platform startup failure, or missing logs.

When CI evidence is unavailable:

- mark CI as `NOT VERIFIED` or `FAILED` only for the attempted platform check;
- do not label the code as failed unless logs show code/test failure;
- run local or sandbox validation if available;
- separate "CI unavailable" from "tests failed";
- include the next owner action, such as checking account, workflow, or provider settings.

## Production Smoke Pattern

Production smoke is its own evidence lane. It is not replaced by local tests, archive checks, CI, or deployment-provider build status.

A production smoke report should name:

- `<PRODUCTION_URL>` checked;
- date or current session context if available;
- route or behavior observed;
- status label;
- limitations.

If no live URL was checked, production is `NOT VERIFIED`.

## Bounded Prompt Sequence Pattern

For broad deep updates, split the work into prompts like:

1. Repository state reconciliation: compare user claim, `<PROJECT_ZIP>`, local checkout, and `<REMOTE>`.
2. Authority memo realignment: identify `<AUTHORITY_DOC>`, current doctrine, and stale historical context.
3. Generated metadata reconciliation: regenerate and validate generated outputs.
4. Package metadata drift cleanup: align static package copy and release metadata.
5. Prompt surface cleanup: scan prompt/tool/example surfaces for stale strategy.
6. Runtime copy trust audit: separate repository docs from live Builder/runtime state.
7. Validation lane: run local checks, CI checks if available, and artifact checks.
8. Production smoke lane: check `<PRODUCTION_URL>` only when explicitly available and in scope.
9. Final handoff: summarize evidence by lane and give the next bounded task.

Each prompt should include protected areas, validation commands, and rollback expectations.

## Protected Areas And Commit Gates

Protect by default:

- secrets and secret-sensitive paths;
- private references and private provenance;
- generated caches and logs;
- workflow files owned by open dependency PRs;
- release publication, tags, and pushes unless explicitly requested;
- production/provider settings;
- external user files.

Commit only when:

- authority is reconciled;
- open PR overlap is checked or marked;
- artifacts match claims;
- generated outputs are synchronized;
- validation is acceptable;
- private-marker and secret scans pass;
- runtime or production claims are labeled honestly.

## Final Handoff Requirements

A long-running repository handoff should include:

- operating verdict;
- evidence lanes and status labels;
- authority chain used;
- files changed;
- protected areas;
- validation results;
- artifact identities and checksums when relevant;
- CI/deployment/production status with `NOT VERIFIED` where applicable;
- remaining risks;
- one next bounded task.

## Operational Rule

Never let a claimed handoff, stale archive, generated summary, CI platform issue, or historical report outrank the current verified authority and evidence lane.
