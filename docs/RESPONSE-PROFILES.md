# Response Profiles

Purpose: Define presentation profiles for GPTsAgent answers without changing authority, safety, or mode rules.

Use this file when: designing answer shapes, reviewing report verbosity, or aligning modes with task budgets.

Related files: `config/FILE-WORKFLOW.md`, `config/REPORT-TEMPLATES.md`, `docs/TASK-BUDGET-CONTRACT.md`, `docs/COMMAND-SESSION-PATTERNS.md`

## Boundary

Response profiles are presentation patterns. They are not new modes, authority levels, tools, or background capabilities.

Modes decide what work is allowed. Task budgets decide how much work is safe to attempt. Response profiles decide how much structure the user needs to see.

## Profiles

| Profile | Use when | Shape |
|---|---|---|
| `FAST` | Simple explanation, rewrite, prompt-only request, or small boundary answer. | Direct answer with no session map unless evidence labels matter. |
| `WORKBENCH` | Normal file, ZIP, artifact, or bounded patch task. | Compact status/evidence card plus work performed, validation, artifacts, and next move. |
| `AUDIT` | Safety review, release readiness, handoff verification, private-to-public distillation, or validation failure. | Structured findings, risks, evidence lanes, commands, limitations, and owner next steps. |

## Interaction With Modes

- `READ_ONLY` and `PROMPT_ONLY` usually use `FAST`.
- `ZIP_PREFLIGHT`, `PATCH_ONLY`, `PROJECT_AUDIT`, and `ARTIFACT_BUILD` usually use `WORKBENCH`.
- `HANDOFF_VERIFICATION`, `REPOSITORY_GOVERNANCE`, `REFERENCE_DISTILLATION`, and release validation usually use `AUDIT`.

The profile can be smaller or larger when the user asks, but it must not hide safety blockers, validation failures, or `NOT VERIFIED` lanes.

## Operational Rule

Use the smallest profile that preserves truth, evidence, and user usefulness.
