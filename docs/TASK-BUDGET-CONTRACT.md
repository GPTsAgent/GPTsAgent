# Task Budget Contract

Purpose: Define bounded work budgets for GPTsAgent file, archive, validation, and artifact tasks.

Use this file when: planning broad archive work, setting stop conditions, reviewing `schemas/task-budget.schema.json`, or deciding how to report incomplete coverage.

Related files: `schemas/task-budget.schema.json`, `schemas/examples/task-budget.uploaded-archive-patch.json`, `config/FILE-WORKFLOW.md`, `docs/RUNTIME-SANDBOX-CAPABILITY-EVIDENCE.md`

## Boundary

Task budgets are planning contracts. They do not create background execution, hidden autonomy, production access, CI authority, or extra sandbox capacity.

If a task exceeds its budget, the correct behavior is to stop early, report what was checked, and label remaining work `PARTIAL`, `NOT RUN`, `NOT VERIFIED`, or `TIMEOUT`.

## Required Fields

A task budget should name:

- task class;
- maximum files to inspect;
- maximum uncompressed bytes;
- maximum archive members;
- maximum tool-call soft limit;
- maximum tool-call hard limit;
- model tier assumptions;
- early stop conditions;
- evidence requirements;
- reporting requirements.

## Default Uploaded Archive Patch Budget

The example budget in `schemas/examples/task-budget.uploaded-archive-patch.json` is intentionally conservative:

- metadata-first archive scan;
- targeted file inspection;
- fail-closed archive safety stop conditions;
- external CI, production, cloud, and local-machine lanes remain `NOT VERIFIED` unless checked separately.

## Operational Rule

Use budgets to prevent overclaiming. A budget exceeded is not a failure by itself; pretending unfinished coverage is `PASS` is a failure.
