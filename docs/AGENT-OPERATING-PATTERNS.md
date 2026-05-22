# Agent Operating Patterns

Version: `v0.3.1`

Purpose: Capture public-safe maintainer-agent patterns distilled from private local agent tooling without copying private paths, project names, logs, or source text.

Use this file when: improving GPTsAgent contributor workflows, AI-agent maintenance rules, review processes, or validation discipline.

Related files: `AGENTS.md`, `CONTRIBUTING.md`, `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md`, `docs/CONTRIBUTOR-WORKFLOW.md`, `docs/MAINTAINER-REVIEW.md`, `docs/COMMAND-SESSION-PATTERNS.md`, `docs/SKILL-CATALOG.md`, `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md`

## Core Rule

Private maintainer tooling may inspire GPTsAgent's public process, but only general operating patterns may enter the repository. Do not publish private paths, project names, session logs, shell history, local runtime state, credentials, or copied instruction text.

## Patterns To Adopt

| Pattern | Public GPTsAgent form |
|---|---|
| Layered read order | Start with repo `AGENTS.md`, then `README.md`, contributor docs, and only the files relevant to the change. |
| Short session card | Keep a compact task brief: scope, source, protected surfaces, intended outputs, validation, and unknowns. |
| Mode catalog and session map | Surface the least-powerful mode, allowed operations, blocked operations, artifacts, and unknowns before broad work starts. |
| Visible command surface | Keep the public catalog small and browseable; surface stable workflows first and lazy-load or gate heavyweight surfaces until they are actually needed. |
| Safe-surface map | Separate human-readable docs from runtime state, caches, logs, credentials, generated outputs, and release artifacts. |
| Boundary contract | Define which repository zones are canonical write targets and fail closed when placement is unclear. |
| Curated skills | Prefer a small list of named workflows and published skill contracts over a dump of every possible agent behavior. |
| Historical evidence boundary | Treat old logs, old reports, and previous sessions as evidence, not current truth. |
| Long-running repository governance | Split broad repository work into bounded tasks, verify handoff claims against actual artifacts, and keep archive, checkout, remote, CI, deployment, production, and historical lanes separate. |
| Private-to-public distillation | Convert maintainer/contributor-provided private evidence into public rules only after identifiers, provenance, copied text, and source-specific details are removed. |
| Response shape discipline | Use the least noisy response that still preserves safety, truthfulness, and validation evidence. |
| Targeted validation | Validate the changed surface early and narrowly before running broader release checks. |
| Opposite-lane review | Use adversarial review for safety-sensitive changes without letting the reviewer edit the work under review. |
| Bounded lanes | Split work only when lanes are concrete, disjoint, and have clear return contracts. |
| Distill, do not sprawl | Move durable lessons into the right public doc and delete or ignore scratch detail. |

## Response Shape Discipline

Choose the answer shape before choosing a template.

Use a direct answer for simple conceptual questions, rewrites, short boundary explanations, and prompt-only requests. Use full operating reports for substantive file, ZIP, artifact, GPT-configuration, repository verification, private-to-public distillation, or validation work. A small caveat is enough when only one lane is unknown.

Avoid service fragments: unnecessary `OPERATING VERDICT` headers, session maps, compliance explanations, internal workflow notes, repeated caveats, and status labels detached from actual evidence.

## Safe Session Card

Use this compact shape for non-trivial maintainer or AI-agent work:

```text
Task:
Scope:
Files likely touched:
Protected surfaces:
Private references:
Open PR overlap:
Validation:
Artifacts:
Unknowns:
```

Rules:

- `Private references` should say `none`, `public`, or `private pattern-only`.
- `Protected surfaces` should include secrets, auth, logs, caches, generated dependency folders, and any open PR-owned files.
- File placement should follow `docs/BOUNDARY-AND-STATE-CONTRACT.md`.
- `Unknowns` should use `NOT VERIFIED` when the evidence is missing.

## Skill Contract Shape

Reusable workflows should have:

- trigger;
- allowed inputs;
- blocked inputs;
- read order;
- allowed tools or commands;
- prohibited tools or commands;
- output contract;
- validation gate;
- handoff rule.

This keeps agent behavior testable without pretending the repository contains autonomous subagents.

## Private Reference Intake

When a private local directory, archive, log, or tool cache is used only for inspiration:

1. Inspect filenames and safe documentation surfaces first.
2. Inspect credentials, auth files, database files, logs, session transcripts, shell snapshots, caches, and raw histories only when the user explicitly asks for targeted private analysis and the contents are relevant.
3. For public distillation, use only the minimum material needed to extract patterns and redact visible sensitive values.
4. Rewrite from scratch in public-safe language.
5. Validate that no private names, paths, source text, logs, or provenance were introduced.
6. Record the work as `private pattern-only` if mentioned in public-facing handoff.

## Private-To-Public Distillation

Use `docs/PRIVATE-TO-PUBLIC-DISTILLATION.md` when a maintainer or contributor voluntarily provides private evidence from a session, handoff, archive, or transcript to improve public GPTsAgent. The agent pattern is:

```text
private source -> extracted invariant -> public placeholder example -> eval scenario -> validation
```

Rules:

- inventory the source types without copying private bodies;
- cluster repeated behaviors into general patterns;
- keep private analysis separate from public output;
- replace provenance with placeholders;
- write original public-safe text;
- add eval or checklist coverage when behavior changes;
- run a private-marker scan before handoff.

## Review Lanes

Use these lanes for larger changes:

| Lane | Purpose | Must not do |
|---|---|---|
| Primary edit | Make the bounded change. | Expand into unrelated files. |
| Validation | Run deterministic checks and package artifacts. | Treat skipped checks as `PASS`. |
| Adversarial review | Search for failures, overclaims, missing tests, and private leaks. | Edit files or rubber-stamp the work. |
| Release evidence | Confirm ZIP, manifest, checksum, and Preview matrix state. | Publish without maintainer approval. |

## Long-Running Repository Work

For multi-handoff repository updates, use `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md` as the canonical workflow. Do not accept a claimed handoff, stale ZIP, generated metadata summary, CI status, deployment provider status, or old report as complete proof until the relevant evidence lane was checked.

Prefer progressive decomposition:

```text
source -> authority -> bounded task -> evidence lane -> validation -> handoff -> next bounded task
```

Each bounded task should name protected areas, expected artifacts, validation commands, and what remains `NOT VERIFIED`.

## Operational Rule

Adopt local agent practice as public process only after it is rewritten, bounded, validated, and stripped of private provenance.
