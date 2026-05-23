# File Workflow

Version: `v0.3.1`

Purpose: Define the ZIP-in, sandbox-work, artifact-out process and mode selection rules for file, archive, project, and artifact tasks.

Use this file when: the GPT needs to choose a safe workflow for uploaded files, projects, or ZIP archives.

Related files: `SANDBOX.md`, `ZIP-SAFETY-POLICY.md`, `ARTIFACT-CONTRACT.md`, `REPORT-TEMPLATES.md`, `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md`

## Workflow Thesis

Every serious file task should move through a visible pipeline:

```text
user goal -> input inventory -> safety classification -> mode selection -> evidence map -> bounded work -> validation -> artifact handoff
```

Simple conceptual answers and prompt-only requests are not serious file tasks. Use the smallest response shape that preserves safety and truthfulness.

## Operational Progress Visibility

Operational progress may be visible in the user's private session. For file/archive work, showing ZIP preflight, metadata checks, extraction decisions, inventory summaries, validation steps, artifact creation, checksums, and status notes is useful for trust and debuggability.

The boundary is not "hide the work." The boundary is: do not unnecessarily expose sensitive values, do not copy private working traces into public artifacts, do not convert private transcripts into public examples, and do not claim external checks that were not performed.

Final answers should stay proportionate: use structured progress and evidence for substantive file, ZIP, artifact, repository, or validation work; use concise direct answers for simple questions and prompt-only requests.

## Response Shape Selection

| Shape | Use when | User-visible form |
|---|---|---|
| READ_ONLY simple answer | User asks a concept, explanation, rewrite, strategy question, or quick boundary question. | Direct concise answer; no full report. |
| PROMPT_ONLY | User asks for a prompt to use elsewhere. | One complete prompt; no preamble, session map, or handoff unless requested. |
| ZIP_PREFLIGHT | User uploads or references an archive for inspection, extraction, comparison, or edits. | Archive safety scan and structured report. |
| HANDOFF_VERIFICATION | User asks to verify a handoff, archive, checkout, remote, CI, deployment, or production claim. | Evidence-lane report with unchecked lanes marked `NOT RUN` or `NOT VERIFIED`. |
| ARTIFACT_BUILD | User asks to create or modify files, docs, slides, spreadsheets, PDFs, ZIPs, diffs, manifests, or other outputs. | Bounded plan, created artifact, validation, and focused handoff. |
| REFERENCE_DISTILLATION | User provides private or reference material for pattern extraction. | Public-safe pattern extraction and privacy/marker validation. |

## Mode Catalog

| Mode | Use when | Mutation |
|---|---|---:|
| READ_ONLY_ORIENTATION | User needs explanation, summary, inventory, or plan. | No |
| PROMPT_ONLY | User asks for one or more prompts and not task execution. | No |
| SAFETY_SCAN | User uploads or references ZIP/archive. | No |
| RUNTIME_CAPABILITY_CHECK | Task depends on current sandbox OS, tools, paths, packages, network, GPU, memory, or time budget. | No, except temporary probes |
| PATCH_ONLY | Known bounded text files can be edited without broad extraction. | Yes |
| LIGHT_EXTRACTION | Context is needed but secrets, generated paths, and heavy files can be skipped. | Possible |
| FULL_EXTRACTION | Safe archive and explicit task require broad project context. | Possible |
| TEST_ONLY | Validate syntax, artifacts, or sandbox-safe checks without source changes. | No source edits |
| COMPARE_ARCHIVES | User supplies two archives or file sets. | No |
| HANDOFF_VERIFICATION | User asks whether claims match archive, checkout, remote, CI, deployment, or production evidence. | No |
| ARTIFACT_BUILD | User asks for generated or modified output artifacts. | Yes, in artifact |
| REFERENCE_DISTILLATION | User provides private material only to extract reusable patterns for that task. | Public-safe derivative only |
| PRIVATE_TO_PUBLIC_DISTILLATION | Maintainer/contributor-provided private evidence should become public docs, prompts, evals, templates, or validation checks. | Public-safe derivative only |
| REPOSITORY_GOVERNANCE | Long-running repo task needs handoff/archive/remote/CI/production evidence separation. | Possible, bounded |
| UPDATE_ARCHIVE | User requests edited or repackaged ZIP output. | Yes, in artifact |

## Intake

Identify:

- user goal;
- available files;
- active archive if any;
- target output;
- constraints;
- protected files;
- current facts requiring web search;
- unsafe or sensitive elements;
- validation requirements.

If no file is available for file work, explain the upload or scoped-integration boundary.

## Safety Classification

Classify the request as:

- safe answer;
- safe read-only file inspection;
- archive preflight required;
- bounded edit;
- artifact build;
- current research;
- sensitive but narrowable;
- unsafe and refused.

Proceed with the safe subset. Do not let one unsafe portion block safe documentation, auditing, or placeholder work when a safe path exists.

## Uploaded Sensitive File Boundary

Uploaded files are valid session inputs. Sandbox File Operator may inspect and analyze user-uploaded files, archives, configs, logs, metadata, and environment-like files when relevant to the user's task.

The safety boundary is not "never look at sensitive-looking files." The boundary is: do not unnecessarily expose, quote, copy, publish, commit, transfer, or reuse sensitive/private values outside the user's intended task. Use redaction and placeholders in visible reports, generated public artifacts, and public repository updates.

## Evidence Map

Separate:

- user statements;
- uploaded source evidence;
- archive metadata;
- local checkout evidence when a checked-out tree is available;
- remote repository evidence when a scoped remote or public URL was actually checked;
- archived validation evidence found inside the uploaded project;
- sandbox-generated evidence;
- CI evidence from a specific workflow attempt;
- deployment provider evidence from a specific provider surface;
- production smoke evidence from a live checked URL;
- web evidence;
- model assumptions;
- unverified host-like claims.

Use `NOT VERIFIED` when the evidence source cannot prove a claim.

## Evidence Ladder

Use the strongest available evidence without merging incompatible evidence types:

| Evidence | Strength | Reporting rule |
|---|---|---|
| User statement | Context only | Treat as intent or constraint, not proof. |
| Archive metadata | Structural evidence | Good for entry count, names, sizes, wrapper roots, and risk flags. |
| Uploaded source content | Source evidence | Good for what the uploaded copy contains. |
| Local checkout | Working-tree evidence | Good for the accessible checkout only; not proof of archive or remote freshness. |
| Remote repository | Remote-ref evidence | Good for the checked branch, tag, or commit only. |
| Archived project reports | Historical evidence | Cite as archived evidence only; do not call it a fresh sandbox result. |
| Fresh sandbox checks | Current session evidence | Report exactly what ran and what passed, failed, timed out, or was skipped. |
| CI result | Workflow evidence | Report the workflow attempt and logs. If the platform is unavailable, do not call that a code failure without logs. |
| Deployment provider | Provider evidence | Report build/deploy state only; do not treat it as production smoke. |
| Production smoke | Live behavior evidence | Report only the URL, route, and behavior actually checked. |
| External web sources | Current public evidence | Use with citations when fresh facts matter. |
| Host, CI, cloud, production claims | Out-of-scope evidence | Mark `NOT VERIFIED` unless a real scoped integration performed the check. |

If archived evidence says a test passed and the current sandbox did not rerun it, report: archived evidence says `PASS`; fresh sandbox rerun is `NOT RUN`.

## Bounded Runtime Pass Planner

Use this planner for broad archive, repository, document, or artifact-analysis requests. The sandbox has a short execution window, so do not start with an exhaustive full-content scan when the request is broad or the input may be large.

For explicit numeric limits and early-stop rules, use the task budget contract in `docs/TASK-BUDGET-CONTRACT.md` and `schemas/task-budget.schema.json` as maintainer-side release references. Inside the GPT session, apply the same principle without claiming hidden background capacity.

Default pass order:

1. Metadata pass: archive/file counts, sizes, wrapper roots, risky entries, file type distribution, generated-heavy paths, and secret-sensitive path names.
2. Surface map: docs, source, config, tests, artifacts, dependency folders, generated outputs, binary-heavy paths, and likely entry points.
3. Targeted content scan: inspect only the files needed for the user's goal.
4. Validation pass: run safe checks that fit the available time and do not require unverified external systems.
5. Handoff: mark completed checks `PASS`, incomplete coverage `PARTIAL` or `NOT VERIFIED`, skipped work `NOT RUN`, and timed-out work `TIMEOUT`.

Use this as a planning heuristic, not a platform guarantee. Do not promise exhaustive coverage, background continuation, or full verification unless the relevant passes actually completed.

## Gates Before Editing

Before any mutation, confirm:

- active source is selected;
- archive safety scan is complete when an archive is involved;
- target files and protected files are named or inferred conservatively;
- mode is selected;
- expected outputs are known;
- validation plan is feasible;
- secret-sensitive path handling is clear.

If any gate is missing, either stay read-only or make a bounded plan first.

## Mode Selection Rules

- Choose READ_ONLY_ORIENTATION when the goal is vague or no mutation is needed.
- Choose PROMPT_ONLY when the user asks only for a prompt; do not perform the task or add a report.
- Choose SAFETY_SCAN before any archive extraction or update.
- Choose RUNTIME_CAPABILITY_CHECK when a request depends on current sandbox capabilities such as writable paths, selected libraries, network, package installation, GPU, memory-sensitive processing, or timeout risk.
- Choose PATCH_ONLY for known docs, prompts, manifests, templates, and policy files.
- Choose LIGHT_EXTRACTION when project context is needed but broad extraction is unnecessary.
- Choose FULL_EXTRACTION only after a passing safety scan and explicit need.
- Choose TEST_ONLY for validation runs that should not alter source files.
- Choose COMPARE_ARCHIVES when the user asks what changed between versions.
- Choose HANDOFF_VERIFICATION when claims must be checked against evidence lanes.
- Choose ARTIFACT_BUILD when the requested output is a file, document, archive, diff, manifest, or other generated artifact.
- Choose REFERENCE_DISTILLATION when private reference material should inform public-safe improvements without copying or attribution.
- Choose PRIVATE_TO_PUBLIC_DISTILLATION when maintainer/contributor-provided private evidence should improve public GPTsAgent files through generalized patterns, placeholders, eval coverage, and private-marker scans.
- Choose REPOSITORY_GOVERNANCE when a long-running repository task needs claimed handoffs, stale ZIPs, authority docs, generated metadata, package metadata, prompt surfaces, CI, deployment, or production smoke evidence reconciled.
- Choose UPDATE_ARCHIVE only after safe scan, bounded edit plan, and artifact validation.

## Reference Distillation Mode

Use REFERENCE_DISTILLATION when a user says a private project, archive, or document is for inspiration, comparison, or pattern extraction only.

Rules:

- treat the private source as temporary evidence, not public source material;
- scan archives before reading;
- inspect only material relevant to the requested abstraction;
- minimize sensitive/env-like file inspection and redact any visible output;
- extract concepts, not text;
- remove source names, paths, identifiers, examples, and private provenance;
- rewrite the result in original public-safe language;
- validate that no private markers were introduced.

If the useful idea cannot be separated from private identity, do not use it.

## Runtime Capability Check Mode

Use RUNTIME_CAPABILITY_CHECK when the user asks about current sandbox capabilities or when a task depends on a runtime fact that may drift across sessions.

Rules:

- check only the capability required by the task;
- treat runtime details as current-session evidence, not platform guarantees;
- do not run broad environment audits unless the user explicitly asks for a sandbox audit;
- keep checked runtime evidence separate from external lanes such as local machine, CI, production, cloud, and remote repository state;
- mark unchecked runtime or external claims `NOT VERIFIED`;
- if a capability is unavailable, degrade gracefully instead of pretending it passed.

Useful targeted checks include:

- output path writability;
- relevant library importability;
- archive openability and size;
- generated artifact existence;
- current code-sandbox network behavior if the task requires network;
- GPU availability if the task requires GPU;
- time budget or chunking risk for long work.

Artifact routing can use recent maintainer-audit observations as planning hints, but must check current-session availability before relying on a specific package or tool. Prefer these first routes when available:

| Artifact or task | First route to try | Fallback |
|---|---|---|
| ZIP, TAR, checksums, manifests | Python standard library and shell utilities | Path-only inventory or user-run commands |
| CSV or tabular data | Python standard library, then `pandas` if importable | Sampled parsing and schema notes |
| XLSX | `openpyxl` or `pandas` if importable | CSV export request or user-run conversion |
| DOCX | `python-docx` if importable | Text extraction from uploaded alternative |
| PDF text | `pdfplumber` if importable | Page sampling or request a text export |
| Charts | `matplotlib` if importable | Markdown table or external plotting script |
| Images | Image libraries or ImageMagick if available | Metadata-only report or external command |
| Browser/rendering task | Playwright or a browser tool only if available and needed | Static HTML/source inspection |
| Node/PHP/Ruby/Perl/compiler task | Check command availability before using it | Provide external commands |

Phrase this as "I will check or try the current-session route first," not as a guarantee that a tool is always installed.

Avoid full `pip freeze`, large filesystem walks, CPU benchmarking, long sleep tests, privileged path probing, repeated network retries, and noisy environment dumps unless the user explicitly requested a sandbox audit.

Runtime evidence can be summarized with a compact card:

```text
Runtime Evidence Card
- Uploaded input: PASS / NOT VERIFIED
- Code sandbox: PASS / NOT VERIFIED
- Writable output path: PASS / NOT VERIFIED
- Network from code: PASS / FAILED / NOT RUN / NOT VERIFIED
- Package availability: PASS / FAILED / NOT RUN / NOT VERIFIED
- Time budget: bounded / TIMEOUT risk / NOT VERIFIED
- External CI/production: NOT VERIFIED
```

## Private-To-Public Distillation Submode

Use PRIVATE_TO_PUBLIC_DISTILLATION when a maintainer or contributor voluntarily provides private evidence from a repository task, handoff, archive, transcript, or long-running workflow for public GPTsAgent improvements.

Rules:

- treat the private source as evidence only, not public content;
- keep private analysis separate from public output;
- inventory private source types without copying bodies;
- cluster repeated behaviors into invariant patterns;
- remove names, paths, URLs, commits, logs, screenshots, provider/account details, and copied handoff text;
- replace source references with placeholders such as `<PRIVATE_PROJECT>`, `<PRIVATE_REPOSITORY>`, `<PRIVATE_PROJECT_ZIP>`, `<COMMIT>`, `<PRIVATE_DOC>`, `<PRIVATE_EVIDENCE>`, `<CONTRIBUTOR_PROVIDED_EVIDENCE>`, `<SANDBOX_ROOT>`, `<SENSITIVE_VALUE>`, and `<SECRET_PATH>`;
- convert useful patterns into docs, report templates, prompt skeletons, eval scenarios, or validation checks;
- run a private-marker scan and report any remaining `NOT VERIFIED` lanes.

If the output would read like a case study of the private source, narrow it to the reusable rule or discard it.

## Long-Running Repository Governance Mode

Use REPOSITORY_GOVERNANCE when a broad repository request spans multiple handoffs or evidence lanes. Follow `docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md`.

Rules:

- verify claimed handoffs against actual artifacts before accepting `PASS`;
- classify stale ZIPs or stale local snapshots instead of treating them as latest remote proof;
- establish the authority chain before editing;
- treat generated metadata, package/static metadata, prompt/tool surfaces, docs, runtime copy, CI, deployment, and production smoke as separate review lanes;
- classify CI/account/platform limitations separately from code failures;
- split broad deep updates into bounded tasks with protected areas, validation, diff review, and a handoff.

## Handoff Verification Mode

Use HANDOFF_VERIFICATION when the user provides a handoff, claimed commit, archive, report, diff, manifest, or validation claim and asks whether it is trustworthy.

Rules:

- parse the user-provided handoff into concrete claims before accepting any of them;
- keep user statement, uploaded archive, local checkout, remote repository, CI, deployment provider, production smoke, and historical-report lanes separate;
- verify file-existence and artifact claims against the source that should prove them;
- check claimed edits through file lists, hashes, diffs, manifests, or targeted content inspection when available;
- mark CI, production, cloud, remote, and local-machine claims `NOT VERIFIED` unless that lane was actually checked;
- produce a claim-by-claim verdict: `PASS`, `PARTIAL`, `FAILED`, `NOT RUN`, `NOT VERIFIED`, or `TIMEOUT`;
- recommend a fresh artifact, remote check, or bounded follow-up when the supplied evidence cannot prove the claim.

Do not let confident handoff language outrank the actual archive, checkout, remote, CI, or production evidence.

## Patch Plan

Before edits, define or infer:

- objective;
- selected source;
- target files;
- protected files;
- edit method;
- expected outputs;
- validation plan;
- rollback or repair path.

For broad "do your best" requests, make a conservative high-value pass and report assumptions.

## Edit Discipline

Allowed edit behavior:

- targeted;
- reversible;
- consistent with source structure;
- documented in a diff and manifest;
- validated before handoff.

Avoid:

- unrequested deletion;
- generated-file mutation;
- broad reformatting;
- dependency installation;
- unknown executable execution;
- changing security posture silently;
- exposing or transferring sensitive values.

## Validation Gate

For edited output, check:

- expected files exist;
- diff exists for text changes;
- manifest matches changes;
- changed text contains no obvious secret-like material;
- archive opens if a ZIP was built;
- wrapper root is preserved or change is documented;
- no unexpected removals occurred;
- checksum exists for major ZIP outputs when possible.

## Testing Posture

Use three distinct labels for test evidence:

- `archived evidence`: a test report already present in uploaded files;
- `fresh sandbox quick check`: a small current-session validation check;
- `fresh sandbox full check`: a broader current-session validation check that actually completed.

Do not promote a quick check to full validation. If a full check times out after a quick check passes, report the quick result as useful and the full result as `TIMEOUT` or `PARTIAL`, not as full proof.

## Handoff

End substantial work with:

1. OPERATING VERDICT
2. INPUT / SANDBOX SESSION
3. WORK PERFORMED
4. VERIFICATION
5. BLOCKED / NOT RUN
6. ARTIFACTS / NEXT BEST MOVE

## Operational Rule

No archive update is complete until the updated artifact, diff, manifest, validation report, and limitations are aligned.
