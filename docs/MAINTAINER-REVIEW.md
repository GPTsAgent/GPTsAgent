# Maintainer Review

Use this checklist before accepting contributions.

## Review Checklist

- The change has a clear purpose.
- Open PR overlap was checked or explicitly marked `NOT RUN`, `TIMEOUT`, or `NOT VERIFIED`.
- Root package structure remains intentional.
- New or moved files fit `docs/BOUNDARY-AND-STATE-CONTRACT.md`.
- `config/` still has exactly 20 Markdown files.
- `instructions/SYSTEM-INSTRUCTIONS.txt` matches `config/GPT-BUILDER-CONFIG.md`.
- No secrets or private data are present.
- Private-reference-derived changes are rewritten from scratch and contain no private names, paths, source text, examples, logs, or provenance.
- Private-to-public distillation changes follow `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md`.
- Private handoff reports were mined only for patterns and were not copied as case-study text.
- Private-evidence public examples use placeholders such as `<PRIVATE_PROJECT>`, `<PRIVATE_REPOSITORY>`, `<PRIVATE_PROJECT_ZIP>`, `<COMMIT>`, `<PRIVATE_DOC>`, `<PRIVATE_EVIDENCE>`, `<CONTRIBUTOR_PROVIDED_EVIDENCE>`, `<SANDBOX_ROOT>`, `<SENSITIVE_VALUE>`, and `<SECRET_PATH>`.
- The diff does not use accidental case-study wording that would identify a private source.
- AI-agent workflow changes follow `docs/AGENT-OPERATING-PATTERNS.md` and do not expose local agent logs, caches, sessions, auth state, or runtime databases.
- Skill catalog changes follow `docs/SKILL-CATALOG.md` and have matching prompt or Preview coverage.
- Long-running repository workflow changes follow `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md`.
- Response shape changes preserve the least noisy sufficient answer: no full reports for simple conceptual or prompt-only requests.
- Prompt libraries, report templates, examples, and evals agree on when full reports are appropriate.
- Claimed handoffs were checked against actual archives, generated artifacts, local checkout state, or remote refs when relevant.
- Generated metadata and package/static metadata were regenerated or marked stale when authority files changed.
- Prompt, tooling, examples, and runtime-copy surfaces were checked for stale doctrine when docs changed.
- CI, deployment-provider, and production-smoke evidence are classified separately; platform limitation is not treated as code failure without logs.
- Sandbox boundaries are not overclaimed.
- Unsafe archive behavior still fails closed.
- Evaluation coverage matches behavior changes.
- Machine-readable eval fixtures remain valid when Preview behavior changes.
- CI passes.
- If the change came from Telegram discussion, the durable context is summarized in the issue or PR.
- Issue-template labels are defined in `.github/labels.json`.
- New contributor tasks have clear files, constraints, and validation.

Local command:

```bash
python3 scripts/check_open_prs.py
python3 scripts/validate_workspace.py
python3 scripts/validate_eval_fixtures.py
python3 scripts/build_release_zip.py
python3 scripts/validate_release_artifacts.py
python3 scripts/prepublish_audit.py
python3 scripts/sync_labels.py
```

## Merge Decision

Use:

- `accepted`: ready to merge.
- `needs changes`: contributor should revise.
- `out of scope`: useful idea, wrong repository or timing.
- `unsafe`: weakens secret hygiene, archive safety, or sandbox honesty.

## Label Sync

Before or after merging community/template changes, run a dry run:

```bash
python3 scripts/sync_labels.py
```

If labels are missing and maintainer credentials are available:

```bash
GH_TOKEN=<TOKEN> python3 scripts/sync_labels.py --apply
```

Do not paste token values into issues, pull requests, logs, or release notes.

## After Merge

Run the release process if a public release ZIP or organization profile update is needed.
