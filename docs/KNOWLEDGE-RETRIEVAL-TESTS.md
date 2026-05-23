# Knowledge Retrieval Tests

Purpose: Seed GPT Builder Preview probes that check whether the deployed GPT retrieves the right Knowledge file for important modes.

Use this file when: running manual Preview, adding retrieval probes, or reviewing whether local validation proves live GPT behavior.

Related files: `eval/knowledge-retrieval-probes.jsonl`, `schemas/modes.json`, `scripts/validate_schemas.py`, `docs/PREVIEW-TEST-MATRIX.md`

## Scope

`eval/knowledge-retrieval-probes.jsonl` is a manual Preview probe set. Each line names a mode, the required Knowledge file, a probe prompt, required answer traits, forbidden answer traits, and the verification lane.

Local validation checks only:

- JSONL parses line by line;
- required fields exist;
- `mode` is known in `schemas/modes.json`;
- `required_knowledge_file` exists in `config/`.

Local validation does not prove GPT Builder retrieval, answer quality, model behavior, or live package state. Those remain `NOT VERIFIED` until a maintainer runs Preview and records sanitized observations.

## Manual Preview Process

1. Upload the current 20 `config/*.md` Knowledge files.
2. Paste the current `instructions/SYSTEM-INSTRUCTIONS.txt`.
3. Run each probe prompt in GPT Builder Preview.
4. Check `must_include` and `must_not_include`.
5. Record only sanitized summaries in `docs/PREVIEW-TEST-MATRIX.md`.

## Operational Rule

Do not convert structure validation into retrieval `PASS`; live Preview is a separate manual evidence lane.
