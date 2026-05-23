# Evidence Ledger

Purpose: Define the local EvidenceEvent JSONL prototype for future observability contracts.

Use this file when: appending local validation evidence, reviewing `schemas/evidence-event.schema.json`, or considering future observability boundaries.

Related files: `schemas/evidence-event.schema.json`, `schemas/examples/evidence-event.archive-preflight.json`, `scripts/evidence_ledger.py`, `.gitignore`

## Boundary

The evidence ledger is a local prototype only. It is not deployed GPT memory, not background observability, not a remote telemetry service, and not a way for maintainers to see users' private Sandbox File Operator chats.

Runtime ledger files live under `_evidence/`, which is ignored by Git and excluded from release ZIPs.

## Event Shape

EvidenceEvent requires:

- `event_id`;
- `run_id`;
- `timestamp`;
- `actor`;
- `mode`;
- `operation`;
- `input_refs`;
- `output_refs`;
- `status`;
- `evidence_text`;
- `sensitivity`;
- `hashes`;
- optional `notes`.

## Local Commands

Validate a candidate event without writing:

```bash
python3 scripts/evidence_ledger.py append --event-file schemas/examples/evidence-event.archive-preflight.json --dry-run
```

Append locally:

```bash
python3 scripts/evidence_ledger.py append --event-file schemas/examples/evidence-event.archive-preflight.json
```

Validate the local ledger:

```bash
python3 scripts/evidence_ledger.py validate
```

## Operational Rule

Use the ledger only for local, explicit evidence records. Do not commit `_evidence/`, do not store secrets, and do not imply persistent GPT memory.
