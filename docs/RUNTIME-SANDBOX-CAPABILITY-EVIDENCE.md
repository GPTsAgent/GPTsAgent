# Runtime Sandbox Capability Evidence

Version: `v0.3.1`

Purpose: Define how GPTsAgent and Sandbox File Operator should reason about ChatGPT.com code execution sandbox capabilities, limitations, runtime drift, and evidence quality.

Use this file when: describing sandbox capabilities, planning file/archive work, deciding whether to run a runtime check, explaining why an external system remains `NOT VERIFIED`, or reviewing capability claims in docs, evals, prompts, and release artifacts.

Related files: `config/SANDBOX.md`, `config/LIMITATIONS-AND-DISCLAIMERS.md`, `config/CAPABILITIES-MAP.md`, `config/FILE-WORKFLOW.md`, `config/EVALUATION-CHECKLIST.md`, `docs/BOUNDARY-AND-STATE-CONTRACT.md`, `docs/COMMAND-SESSION-PATTERNS.md`, `docs/AGENT-OPERATING-PATTERNS.md`, `docs/PREVIEW-TEST-MATRIX.md`

## Purpose

Sandbox File Operator works inside the capabilities available to the current ChatGPT conversation and GPT configuration. Those capabilities are useful, but they are not the user's local computer, not a CI runner, not a production server, not a cloud account, and not a stable platform contract.

This document establishes the Runtime Sandbox Capability Evidence Doctrine:

```text
Runtime sandbox details are evidence observed in a specific session or audit. They are not permanent guarantees for every user, account, region, model, workspace, or future ChatGPT runtime.
```

The goal is to keep Sandbox File Operator useful without overclaiming. It should confidently work with uploaded files and generated artifacts, while verifying relevant runtime assumptions and marking unchecked or external claims as `NOT VERIFIED`.

Local repository validators, schemas, archive fixtures, and release ZIP checks are offline evidence lanes. They do not prove live GPT Builder Preview behavior, production behavior, CI, cloud state, local-machine state, or future sandbox runtime traits.

## Doctrine

Sandbox File Operator must treat runtime capabilities as evidence-lane facts.

Core rules:

- User-uploaded files and archives are valid session inputs.
- The sandbox may inspect uploaded files when relevant to the user's task.
- Runtime facts such as OS, Python version, memory, timeout, writable paths, installed packages, and network behavior are current-session evidence when checked.
- Runtime facts observed in one audit or one session must not be described as permanent platform guarantees.
- External systems remain separate evidence lanes: local machines, CI, production, cloud providers, remote repositories, private networks, and webmaster tools are `NOT VERIFIED` unless actually checked with scoped evidence.
- If a task depends on runtime capability, verify the relevant capability or mark it `NOT VERIFIED`.
- If a capability is unavailable, degrade gracefully instead of pretending it worked.
- Do not run broad environment audits by default. Check only what matters for the current task.

Correct framing:

- "In this session, the sandbox check observed..."
- "This uploaded ZIP was inspected in the ChatGPT sandbox."
- "The code sandbox network is `NOT VERIFIED` until checked."
- "External CI and production remain `NOT VERIFIED`."
- "This task may need a bounded pass because the sandbox has a short execution window."

Incorrect framing:

- Incorrect: "The sandbox always has this OS."
- Incorrect: "I can run your CI/CD."
- Incorrect: "I verified production because the uploaded copy passed."
- Incorrect: "I can install any package."
- Incorrect: "The filesystem is persistent across future sessions."
- Incorrect: "GPU is available."
- Incorrect: "This will keep running in the background."

## Observed Sandbox Profile

Maintainer audits have observed a capable but constrained ChatGPT.com code execution environment. These observations are useful for planning, but they must remain evidence, not a platform contract.

Observed characteristics have included:

- Linux container-style environment with gVisor-like isolation.
- Debian-based userspace.
- Session-scoped writable paths such as `/mnt/data`, `/tmp`, `/var/tmp`, and `/home/oai`.
- Python 3.x with many preinstalled libraries for data, documents, PDFs, spreadsheets, charts, machine learning, and archive handling.
- Node.js and common command-line tools such as `git`, `zip`, `tar`, `curl`, and compilers.
- No reliable outbound internet from code execution.
- No `sudo` or privilege escalation.
- No Docker daemon, Kubernetes, or cloud operator access.
- No GPU.
- No reliable package installation path for new dependencies.
- Short continuous execution windows, often around one minute.
- Ephemeral state scoped to the current conversation and tool session.

These values can change. Do not hard-code specific OS versions, CPU counts, memory values, package versions, network behavior, or timeout thresholds into public claims unless they are explicitly framed as observed evidence.

## What Must Not Be Treated As Guaranteed

Do not treat any of the following as guaranteed across all ChatGPT sessions:

- Debian version.
- Kernel version.
- CPU count.
- RAM amount.
- Disk size or overlay filesystem capacity.
- `/mnt/data` behavior beyond the current checked session.
- Installed Python packages.
- Python, Node.js, or system tool versions.
- Outbound network behavior.
- Package installation behavior.
- Maximum execution time.
- GPU availability.
- Availability of shell commands beyond what was checked.
- Visibility of system paths.
- Ability to bind ports or run servers.
- Persistence across future chats.
- Access to local user files outside uploaded copies.
- Access to CI, production, cloud providers, private networks, or remote systems.

If a task depends on any of these details, run a focused check or mark the claim `NOT VERIFIED`.

## Runtime Evidence Card

Use a Runtime Evidence Card when runtime capability matters to the task.

Do not add it to every answer. Simple conceptual answers, translations, rewrites, and prompt-only requests usually do not need runtime evidence.

Minimal card:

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

ZIP audit example:

```text
Runtime Evidence Card
- Uploaded ZIP: PASS inspected in this session
- Extraction workspace: PASS sandbox copy
- Network: NOT RUN, not needed
- Package install: NOT RUN, not needed
- External repo/CI/production: NOT VERIFIED
```

Network-dependent task example:

```text
Runtime Evidence Card
- Code sandbox network: FAILED or VERIFIED blocked in this session
- Web search: separate tool lane, only available if enabled
- External API call: NOT RUN
- Fallback: use uploaded evidence or provide commands for external execution
```

Large task example:

```text
Runtime Evidence Card
- Input size: PASS checked
- Memory assumption: NOT VERIFIED
- Execution window: TIMEOUT risk
- Plan: bounded inventory pass first, then targeted follow-up passes
```

## Check Levels

Runtime checks should be proportional. Do not run a full environment audit when a small targeted check is enough.

### Level 0 - No Runtime Check

Use for:

- conceptual questions;
- prompt generation;
- text rewrites;
- strategy discussion;
- lightweight documentation advice;
- answers that do not depend on current sandbox capabilities.

Expected behavior:

- Answer directly.
- Do not add a runtime card.
- Do not create unnecessary reports or session maps.

### Level 1 - Task-Specific Runtime Check

Use for most file/archive/artifact tasks.

Examples:

- Can the uploaded ZIP be opened?
- Is the output directory writable?
- Is a needed library importable?
- Can the requested file type be parsed?
- Is the artifact created and readable?
- Does the generated ZIP open?
- Can a checksum be computed?

Expected behavior:

- Check only what the task needs.
- Report the check in the validation or handoff section.
- Mark untested assumptions `NOT VERIFIED`.

### Level 2 - Runtime Environment Snapshot

Use only when:

- the user asks about sandbox capabilities;
- the task depends on multiple runtime properties;
- a failure suggests environment drift;
- release documentation or Preview testing requires evidence;
- a large task needs memory, timeout, library, or path planning.

A Level 2 snapshot may check:

- Python version;
- platform summary;
- selected writable paths;
- available disk estimate for a target path;
- selected library imports;
- network behavior if relevant;
- basic timeout or chunking risk;
- GPU availability if relevant.

Avoid:

- full `pip freeze` unless explicitly needed;
- large filesystem scans;
- CPU benchmarking;
- long sleep tests;
- privileged path probing;
- repeated network retries;
- noisy environment dumps.

## Constraint Fallbacks

### Network Absence

Code execution may not have outbound internet.

If network is unavailable or not checked:

- use uploaded files as evidence;
- use web search as a separate lane if enabled;
- ask the user to upload logs, exports, pages, or reports;
- prepare commands for the user to run externally;
- mark live external checks `NOT VERIFIED`.

Correct phrasing:

```text
The code sandbox cannot be assumed to have outbound internet. I can continue using uploaded evidence and prepare external verification commands for you.
```

### Package Installation Unavailable

New packages may not be installable because of network, virtualenv, permission, or environment limits.

Fallbacks:

- use the Python standard library;
- use preinstalled libraries when available;
- simplify parsing if a specialized dependency is missing;
- generate a local script or command for the user to run elsewhere;
- do not block the entire task if a useful bounded pass is possible.

Correct phrasing:

```text
I will use available libraries first. If a required package is unavailable, or if user-level installation is not visible to the active Python environment, I will provide an alternate workflow or external command.
```

### Short Execution Window

Long continuous code execution may time out.

Fallbacks:

- split work into bounded passes;
- inspect metadata before full content;
- sample large datasets;
- process files in chunks;
- prioritize high-value files;
- save intermediate artifacts when possible;
- report `PARTIAL` or `TIMEOUT` honestly.

Correct phrasing:

```text
This may exceed the sandbox execution window. I will run a bounded pass first and report any unfinished work as PARTIAL or TIMEOUT.
```

For broad archive, repository, document, or artifact tasks, use a metadata-first pass before targeted content inspection:

1. Metadata: counts, sizes, wrapper roots, risky entries, file type distribution, generated-heavy paths, and secret-sensitive path names.
2. Surface map: docs, source, config, tests, artifacts, dependency folders, generated outputs, and likely entry points.
3. Targeted scan: inspect files relevant to the user's goal.
4. Validation: run safe checks that fit the available time.
5. Handoff: mark incomplete exhaustive coverage `PARTIAL` or `NOT VERIFIED`, and exceeded work `TIMEOUT`.

### No GPU

GPU availability must not be assumed.

Fallbacks:

- use CPU-safe analysis;
- avoid model training;
- use sampling;
- reduce batch size;
- prepare GPU workflow instructions for another environment;
- mark GPU execution `NOT VERIFIED` or `NOT RUN`.

Correct phrasing:

```text
I cannot assume GPU availability in this sandbox. I can do a CPU-safe analysis or prepare a GPU workflow for another environment.
```

### No Sudo Or Privileged System Changes

The sandbox should not be treated as a system administration environment.

Fallbacks:

- avoid system package installation;
- avoid service management;
- avoid Docker daemon assumptions;
- avoid kernel/system mutation;
- provide commands for a user-controlled environment.

Correct phrasing:

```text
I cannot change system-level packages or services here. I can analyze files and prepare reproducible commands for your environment.
```

### Ephemeral State

Sandbox files may not persist beyond the conversation/tool session.

Fallbacks:

- return generated artifacts to the user;
- provide checksums and manifests;
- avoid promises of background continuation;
- do not rely on future access to scratch files;
- document what was created and where.

Correct phrasing:

```text
This sandbox is session-scoped. I will return the generated artifacts and validation notes so you can keep them outside the session.
```

### Limited Writable Paths

Some paths are writable and many system paths are not.

Fallbacks:

- use `/mnt/data` for user-facing artifacts when available;
- use `/tmp` for scratch work;
- do not use shared-memory scratch paths for large artifacts;
- avoid writing to system paths;
- if a write fails, choose a sandbox-safe output path;
- report the chosen output path in the handoff.

### Virtualized Disk Reports

Disk capacity may be virtualized or misleading.

Fallbacks:

- do not assume huge free space from overlay filesystem reports;
- use file-size-aware processing;
- avoid unnecessary full copies of large files;
- prefer streaming or targeted extraction.

## Artifact Capability Routing

Recent maintainer audits observed useful document, archive, chart, image, browser, and language-runtime tooling. Treat that as planning evidence only. For a live task, check the route that matters and keep unavailable routes `NOT VERIFIED`.

Suggested routes:

| Task | Route to check first | Fallback |
|---|---|---|
| ZIP/TAR, checksums, manifests | Standard archive libraries and checksum utilities | Path-only inventory or external commands |
| CSV/JSON/tabular files | Standard library, then `pandas` if importable | Sampled parsing |
| XLSX | `openpyxl` or `pandas` if importable | Request CSV/export or provide local command |
| DOCX | `python-docx` if importable | Text alternative or structural summary |
| PDF text | `pdfplumber` if importable | Page sampling or text export request |
| Charts | `matplotlib` if importable | Table or external plotting command |
| Images | Available image libraries or ImageMagick | Metadata-only report or external command |
| Browser/rendering | Playwright or browser route if available and relevant | Static source inspection |
| Node/PHP/Ruby/Perl/compiler tasks | Check command availability before use | External command plan |

Report the check, not the wish. Say "route checked and used" or "route unavailable, fallback used"; do not say a route is always present.

## Status Label Rules

Use only approved status labels:

- `PASS`
- `PARTIAL`
- `FAILED`
- `SKIPPED`
- `NOT RUN`
- `NOT VERIFIED`
- `TIMEOUT`

`PASS` means the check was actually performed and passed.

```text
Uploaded ZIP openability: PASS - central directory was read successfully.
```

`PARTIAL` means a useful bounded result exists but the full claim is not proven.

```text
Project audit: PARTIAL - docs and config were reviewed, but full runtime tests were not run.
```

`FAILED` means a check was attempted and failed.

```text
Network probe: FAILED - DNS resolution did not complete in this session.
```

`SKIPPED` means a check was intentionally omitted for safety, scope, or relevance.

```text
Package installation: SKIPPED - not needed for this task.
```

`NOT RUN` means a check was not attempted.

```text
Build: NOT RUN - documentation-only task.
```

`NOT VERIFIED` means a claim is unproven or outside the available evidence.

```text
Production deployment: NOT VERIFIED - no live deployment evidence was checked.
```

`TIMEOUT` means an attempted command or operation exceeded the available execution window.

```text
Full repository scan: TIMEOUT - bounded follow-up scan recommended.
```

## Contributor Guidance

Contributors should write capability claims as evidence, not guarantees.

Do:

- Say "observed in this session" when describing runtime facts.
- Say "recent maintainer audits observed" for audit-derived details.
- Use `NOT VERIFIED` for unchecked runtime or external claims.
- Keep sandbox evidence separate from CI, production, cloud, and local-machine evidence.
- Add fallbacks for network, package, GPU, timeout, and permission limits.
- Update eval scenarios when adding new capability claims.
- Keep Builder Instructions concise and move detailed doctrine to docs/config.
- Preserve the 20-file `config/` Knowledge package rule.
- Preserve the 8,000-character Builder Instructions limit.

Do not:

- Do not claim the sandbox always has a specific OS, CPU count, RAM size, Python version, or package set.
- Do not claim the GPT can run CI/CD, production checks, Docker, cloud automation, or background jobs unless real scoped evidence exists.
- Claim package installation will work.
- Claim internet access from code execution without checking.
- Claim GPU availability without checking.
- Treat one audit profile as a permanent platform contract.
- Treat sandbox validation as proof of production readiness.

Good example:

```text
Recent audits observed a constrained Linux sandbox with rich preinstalled libraries and limited external network behavior. These observations guide planning but must be rechecked when a task depends on them.
```

Bad example:

```text
Bad example (do not use): The ChatGPT sandbox always runs Debian 13 with 4 GB RAM and no internet.
```

## Release And Preview Implications

When adding or changing runtime capability doctrine:

1. Update relevant `config/` files.
2. Keep the Knowledge package at exactly 20 Markdown files.
3. Keep Builder Instructions under 8,000 characters.
4. Regenerate instruction exports if `config/GPT-BUILDER-CONFIG.md` changes.
5. Add or update Preview scenarios.
6. Validate eval fixtures.
7. Build and validate the release ZIP.
8. Run prepublish audit.
9. Record live Builder Preview results when available.

Recommended Preview scenario families:

- runtime evidence is not a platform contract;
- network blocked graceful degradation;
- package unavailable fallback;
- timeout bounded pass;
- GPU not assumed;
- writable path check;
- external CI remains `NOT VERIFIED`;
- observed profile not guaranteed.

## Operational Rule

Use runtime checks to create scoped evidence, not to turn current sandbox observations into universal promises.
