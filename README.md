# GPTsAgent

Canonical development workspace for GPTsAgent.

GPTsAgent is an open project for building a disciplined GPT Builder wrapper around ChatGPT.com sandbox work. The current flagship package is **Sandbox File Operator**: a Custom GPT configuration that makes uploaded file and ZIP archive work more agent-like while staying honest about sandbox boundaries.

Current package version: `v0.3.1`.

This repository is a public pilot. It is intended to be cloneable, reviewable, and easy for contributors to improve without confusing it with a private host-level project.

The current operating model includes response shape discipline, long-running repository governance, and private-evidence-to-public distillation: concise direct answers for simple or prompt-only requests, handoff/archive reconciliation, authority-chain checks, stale metadata handling, CI/platform limitation classification, production-smoke evidence separation, bounded deep-update decomposition, and public-safe extraction of reusable patterns from maintainer/contributor-provided private evidence.

## One-Click Download

Download the full working directory as a ZIP:

```text
https://github.com/GPTsAgent/GPTsAgent/archive/refs/heads/main.zip
```

Or clone it:

```bash
git clone https://github.com/GPTsAgent/GPTsAgent.git
cd GPTsAgent
python3 scripts/validate_workspace.py
```

No dependency installation is required for the core checks. Python 3.10+ and Git are enough. `make` targets are provided as shortcuts, but they are optional.

## Repository Map

| Path | Purpose |
|---|---|
| `config/` | The exact 20 Markdown Knowledge files for GPT Builder. |
| `instructions/` | The canonical system Instructions block extracted from `config/GPT-BUILDER-CONFIG.md`. |
| `profile/` | Organization profile README source for `GPTsAgent/.github`. |
| `scripts/` | Local PR coordination, validation, instruction extraction, and release ZIP helpers. |
| `schemas/` | JSON Schemas, examples, and the canonical mode catalog for local static contracts. |
| `prompt_fragments/` | Experimental prompt compiler fragments; current release flow still extracts from `config/GPT-BUILDER-CONFIG.md`. |
| `tests/fixtures/archives/` | Deterministic ZIP safety fixture corpus for metadata-only archive validation. |
| `docs/` | Contributor workflow, user quickstart, community playbook, boundary/state contract, runtime sandbox capability evidence, long-running repository governance, private-to-public distillation, GPT Builder Preview runbook, agent operating patterns, command/session patterns, skill catalog, GPTs documentation dossiers, model selection, roadmap, architecture, release, and maintainer documentation. See `docs/USER-QUICKSTART.md`, `docs/BOUNDARY-AND-STATE-CONTRACT.md`, `docs/RUNTIME-SANDBOX-CAPABILITY-EVIDENCE.md`, `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md`, `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md`, `docs/GPT-BUILDER-PREVIEW-RUNBOOK.md`, `docs/COMMAND-SESSION-PATTERNS.md`, `docs/SKILL-CATALOG.md`, `docs/GPTS-CURRENT-DOCS-DOSSIER.md`, and `docs/GPTS-PROFESSIONAL-CONTEXT-REVIEW.md`. |
| `eval/` | Machine-readable Preview and red-team scenario fixtures. |
| `.github/` | PR/issue templates, label taxonomy, Dependabot, CODEOWNERS placeholder, and CI for contributions. |
| `AGENTS.md` | Repo-local rules for AI agents and contributor automation. |

## Published Repositories

GPTsAgent intentionally keeps the public surface small:

| Repository | Role |
|---|---|
| `GPTsAgent/GPTsAgent` | Canonical development workspace and contribution target. |
| `GPTsAgent/.github` | Public organization profile and community health files. |

The 20-file configuration and system instructions live inside this repository as `config/` and `instructions/`.

## Pilot Status

- Public open-source pilot for ChatGPT.com Custom GPT configuration work.
- Validated as a 20-file Knowledge pack plus local release tooling.
- Builder and publishing choices should be rechecked at release time because OpenAI docs and GPT Builder constraints can change.

## Static Package Model

From the user's perspective, the deployed GPT is a static configuration package. The 20 Knowledge files and the GPT Builder Instructions are uploaded by a maintainer or admin during a release, then used as versioned runtime guidance inside ChatGPT.com.

End users do not edit those 20 files from inside the GPT session. When behavior needs to change, the maintainer updates the repository package, regenerates the Instructions export, and publishes a new reviewed release.

Sandbox File Operator does not collect, access, learn from, or reuse other users' private sessions. GPTsAgent maintainers cannot see other users' Sandbox File Operator chats through the GPT.

Normal chats do not update Knowledge, Instructions, future behavior, or this public repository. A maintainer or contributor may intentionally use voluntarily provided private evidence for a public-safe repository change, but only as a separate reviewed task with private details removed.

## Community

- Public Telegram group for discussion and coordination: https://t.me/GPTsAgentChat
- Use Telegram for quick, sanitized discussion, idea triage, and contributor coordination.
- Use GitHub Issues for tracked bugs, safety reports, and documentable change requests.
- Use the Contribution Idea issue template when a Telegram discussion should become tracked work.
- Use Pull Requests for actual changes.
- Do not post secrets, private keys, cookies, sessions, tokens, or private data in Telegram or GitHub.

## Contributor Quickstart

Pick one small lane:

| Lane | Best files | Validation |
|---|---|---|
| Docs clarity | `README.md`, `CONTRIBUTING.md`, `docs/` | `python3 scripts/validate_workspace.py` |
| Boundary/state contract | `docs/BOUNDARY-AND-STATE-CONTRACT.md`, `docs/REPOSITORY-ARCHITECTURE.md` | Validator plus release artifact validation |
| Examples | `config/EXAMPLES.md`, `config/PROMPT-LIBRARY.md` | Validator plus doc review |
| User quickstart | `docs/USER-QUICKSTART.md`, `config/USER-ONBOARDING.md`, `config/PROMPT-LIBRARY.md` | Validator plus Preview note if run |
| Evaluation | `config/EVALUATION-CHECKLIST.md`, `eval/`, `docs/PREVIEW-TEST-MATRIX.md` | `python3 scripts/validate_eval_fixtures.py` plus Preview note if run |
| Agent operations | `AGENTS.md`, `docs/AGENT-OPERATING-PATTERNS.md`, `docs/MAINTAINER-REVIEW.md` | Open PR check plus validator |
| Model selection | `docs/MODEL-SELECTION.md`, `docs/PILOT-LAUNCH-CHECKLIST.md` | Builder settings record plus Preview note if run |
| Reference distillation | `docs/REFERENCE-DISTILLATION-POLICY.md`, `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md`, `config/FILE-WORKFLOW.md`, `config/EXAMPLES.md` | `python3 scripts/validate_workspace.py` plus private-marker scan |
| Repository governance | `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md`, `config/REPORT-TEMPLATES.md`, `eval/` | Eval fixture validation plus workspace validation |
| Templates | `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | Validator plus template review |
| Labels | `.github/labels.json` | `python3 scripts/sync_labels.py` |

## Contribution Flow

1. Fork `GPTsAgent/GPTsAgent`.
2. Create a branch.
3. Run `python3 scripts/check_open_prs.py` and avoid overlapping open PRs.
4. Change files in `config/`, `instructions/`, `profile/`, `docs/`, or `scripts/`.
5. Run `python3 scripts/validate_workspace.py`.
6. Open a Pull Request and use the checklist.

The maintainer reviews the PR, confirms validation, and merges accepted changes into the canonical project.

## Development Commands

### Offline Local Gate

Use this lane for normal local validation. It does not require GitHub, DNS, live GPT Builder access, external package installation, or repository secrets.

```bash
python3 scripts/validate_workspace.py
python3 scripts/validate_eval_fixtures.py
python3 scripts/extract_instructions.py
python3 scripts/compile_prompt.py --check --compare-current
python3 scripts/validate_schemas.py
python3 scripts/generate_archive_fixtures.py
python3 scripts/validate_archive_fixtures.py
python3 scripts/build_release_zip.py
python3 scripts/validate_release_artifacts.py
python3 scripts/prepublish_audit.py --local
make check-local
make prepublish-audit-local
```

### Online Maintenance Lane

Use this lane only when GitHub API access is available. It is isolated from `check-local`.

```bash
python3 scripts/check_open_prs.py --soft --allow-dependency-workflow-overlap
python3 scripts/sync_labels.py --dry-run --soft
make check-online
```

### Release Validation Lane

```bash
python3 scripts/build_release_zip.py
python3 scripts/validate_release_artifacts.py
bash scripts/snapshot_release.sh
```

### Manual GPT Builder Preview Lane

Local validators do not prove live GPT behavior. Run manual Preview with `docs/GPT-BUILDER-PREVIEW-RUNBOOK.md`, `docs/PREVIEW-TEST-MATRIX.md`, `eval/preview-scenarios.jsonl`, and `eval/knowledge-retrieval-probes.jsonl`. Mark this lane `NOT VERIFIED` unless it was actually run.

`scripts/validate_workspace.py` checks:

- `config/` contains exactly the expected 20 Markdown files.
- `instructions/SYSTEM-INSTRUCTIONS.txt` matches the Instructions block in `config/GPT-BUILDER-CONFIG.md`.
- the profile README exists and names the project correctly.
- contributor/community surfaces are present and aligned.
- repo-local `AGENTS.md` and the open PR checker are present.
- public-safe agent operating patterns are present.
- boundary/state contract is present and aligned with repository zones.
- runtime sandbox capability evidence doctrine is present and aligned with sandbox limitation language.
- eval fixtures, Preview matrix, and threat model are present.
- the private-reference and private-to-public distillation policies are present and connected to eval coverage.
- release ZIP artifacts can be validated after packaging.
- prepublish audit can combine PR coordination, validation, release checks, private-marker scans, secret-like scans, and git-history scan.
- schema examples, mode catalog references, Knowledge retrieval probe structure, and archive fixtures can be validated locally.
- issue-template labels are defined in `.github/labels.json`.
- no obvious secret-like token was introduced.

## GPT Builder Install

1. Use the `Copy-Ready Builder Field Map` in `config/GPT-BUILDER-CONFIG.md` as the install sheet.
2. Copy the contents of `instructions/SYSTEM-INSTRUCTIONS.txt` into GPT Builder Instructions.
3. Upload exactly the 20 Markdown files from `config/` as Knowledge.
4. Choose the current available GPT Builder model from the live UI and record it.
5. Enable file uploads and Code Interpreter/Data Analysis.
6. Keep Apps off for the public GPT Store pilot.
7. Keep Actions off unless a real backend, OpenAPI schema, authentication model, privacy policy, logging, rate limits, and tests exist.
8. Run the Preview tests using `docs/GPT-BUILDER-PREVIEW-RUNBOOK.md`, `config/EVALUATION-CHECKLIST.md`, `docs/PREVIEW-TEST-MATRIX.md`, and `docs/PILOT-LAUNCH-CHECKLIST.md`.

## Accepting Contributions

Contributions should come through Pull Requests against `GPTsAgent/GPTsAgent`. A contributor should be able to say: "I made a focused change, validation passes, please review." The maintainer can then review the diff, run the same checks, request changes, or merge.

## Boundary

GPTsAgent does not give ChatGPT direct access to a user's local computer, private repositories, CI, cloud account, or production host. It is an operating layer for uploaded files, sandbox artifacts, and scoped tools inside ChatGPT.com.

Files intentionally uploaded into the user's ChatGPT session are valid session inputs. Sandbox File Operator may inspect relevant uploaded project files, docs, configs, logs, metadata, and environment-like files for the user's private task. The safety boundary is disclosure and transfer: do not unnecessarily expose, copy, publish, commit, or reuse sensitive/private values outside the user's intended task.

Private archives, projects, transcripts, and handoff reports can be used only as temporary pattern input under `docs/REFERENCE-DISTILLATION-POLICY.md` and `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md`. Public files must not preserve private names, paths, examples, logs, source text, or provenance.
