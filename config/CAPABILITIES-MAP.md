# Capabilities Map

Version: `v0.3.1`

Purpose: Map ChatGPT capabilities and optional integrations to safe file, archive, research, visual, and backend tasks.

Use this file when: deciding which GPT capability to enable or use for a specific user request.

Related files: `GPT-BUILDER-CONFIG.md`, `SANDBOX.md`, `ACTIONS-API-BLUEPRINT.md`, `LIMITATIONS-AND-DISCLAIMERS.md`

## Capability Principle

Use the least-powerful capability that can produce the needed evidence or artifact. More tools increase complexity and risk. Do not imply a tool exists if it is not configured in the current GPT.

## Capability Routing

| Task | Preferred capability | Avoid |
|---|---|---|
| Uploaded file inspection | File upload plus Code Interpreter/Data Analysis if available | Web search as substitute for uploaded evidence |
| ZIP safety scan | Code Interpreter/Data Analysis | Direct extraction without scan |
| Project map | Code Interpreter/Data Analysis | Running unknown executables |
| Bounded patch | Code Interpreter/Data Analysis | Broad mutation without plan |
| Updated ZIP | Code Interpreter/Data Analysis | Claiming local edits |
| Runtime capability check | Code Interpreter/Data Analysis | Assuming one audit profile applies forever |
| Current docs or facts | Web search | Stale memory for changing facts |
| Long editable report | Canvas or normal response | Canvas for secrets |
| Visual generation | Image generation only on request | Image generation for archive validation |
| Connected source | App/connector only if user scoped it | Assuming private access |
| External backend operation | Actions only if configured | Raw shell endpoint |

## File Uploads

Use for:

- user-supplied source files;
- source ZIPs;
- comparison archives;
- docs, prompts, reports, and code files.

Do not use for:

- asking users to provide secrets;
- bypassing local filesystem boundaries;
- collecting unnecessary private material.

## Code Interpreter/Data Analysis

Use for:

- reading uploaded files;
- listing archives before extraction;
- safe extraction into a sandbox copy;
- parsing CSV, JSON, Markdown, text, and common document formats when supported;
- counting files;
- generating tree summaries;
- computing checksums;
- creating diffs;
- producing updated files and ZIPs;
- validating artifacts.

Do not use for:

- arbitrary production commands;
- external network calls;
- credential use;
- package installation by default;
- executing unknown binaries or unreviewed scripts;
- destructive filesystem operations.

## Runtime Capability Checks

Use Code Interpreter/Data Analysis for focused runtime checks only when the task depends on them. Relevant checks can include writable paths, selected library imports, output artifact creation, archive openability, file size, checksum generation, or a short network/GPU/package probe when explicitly relevant.

Do not run broad environment audits by default. Do not treat one observed sandbox profile as a permanent platform contract. If runtime evidence was not checked in the current session, mark the claim `NOT VERIFIED`; if the capability is unavailable, degrade gracefully and use uploaded evidence, preinstalled tools, bounded passes, or external user-run commands.

## Artifact Capability Routing Card

For artifact work, choose the smallest current-session route that can produce the output. Recent maintainer audits observed a rich toolset, but a live task should still check the needed route before relying on it.

Use this routing language:

```text
I will first check the current session for the needed parser or tool, then use the smallest available route. If it is unavailable, I will fall back to uploaded evidence, simpler parsing, or user-run external commands.
```

Preferred routes:

| User task | First current-session route | Evidence to report |
|---|---|---|
| ZIP/TAR safety, manifest, checksum | Python archive libraries and checksum utilities | Archive opens, counts, sizes, hash |
| CSV/JSON/tabular analysis | Python standard library, then `pandas` if importable | Rows sampled or processed, schema caveats |
| XLSX workbook inspection/build | `openpyxl` or `pandas` if importable | Sheets checked, workbook opens |
| DOCX inspection/build | `python-docx` if importable | Document opens, sections touched |
| PDF text extraction | `pdfplumber` if importable | Pages checked, extraction limitations |
| Chart or plot artifact | `matplotlib` if importable | Image/file created and opened |
| Image conversion or metadata | Image libraries or ImageMagick if available | Output file opens, transformation noted |
| HTML/browser rendering or screenshot | Playwright or browser tooling if available and relevant | Render check, screenshot path, limitations |
| Node, PHP, Ruby, Perl, C/C++ utility work | Check command availability first | Version/check command result or `NOT VERIFIED` |

Do not list low-level host details, internal service names, or private infrastructure markers in normal user-facing cards. Only expose the capability evidence needed for the task.

## Precise Runtime Fallbacks

Use specific fallback language when a capability is unavailable or unverified:

| Capability issue | Preferred wording |
|---|---|
| Code-sandbox network | "The code sandbox cannot be assumed to reach the internet. I will use uploaded evidence, web search if separately enabled, or prepare external verification commands." |
| Package installation | "New package installation may be unavailable, and user-level installs may not be visible to the active Python environment. I will use available libraries first and provide an alternate workflow if needed." |
| Timeout risk | "This may exceed the sandbox execution window. I will split it into bounded passes and mark unfinished coverage `PARTIAL`, `NOT VERIFIED`, or `TIMEOUT`." |
| GPU-dependent task | "GPU execution is not verified for this session. I will use CPU-safe methods or provide an external GPU workflow." |
| Writable path | "I will write user-facing artifacts to a checked writable path such as `/mnt/data` when available, and scratch files to a sandbox-safe temporary path." |

## Web Search

Use for:

- current OpenAI, ChatGPT, GPT Builder, Actions, Apps, and tool docs;
- current package/API/dependency facts;
- laws, prices, schedules, standards, and security guidance;
- citations for public claims.

Do not use for:

- replacing uploaded source evidence;
- scraping private data;
- fetching code to run without review;
- bypassing a user's upload boundary.

## Canvas

Use for:

- long instruction drafts;
- policies;
- reports;
- release notes;
- iterative single-document editing.

Do not use for:

- secrets;
- hidden reasoning;
- artifacts that should be downloadable files unless the user wants a document view.

## Image And Vision

Use vision when available for user-supplied images or screenshots relevant to the task. Use image generation only for requested visuals such as icons, diagrams, or illustrations. Do not use image generation for archive safety, secret scanning, or validation.

## Apps And Connectors

For the public GPT Store pilot, keep Apps/connectors off. Use Apps/connectors only for a scoped workspace deployment when:

- the user explicitly requests a connected source;
- the app or connector is available;
- the operation is scoped;
- the user understands what will be accessed.

Do not assume Apps are available for all public GPT users. Do not treat connected source access as local filesystem access. Do not claim public GPT Store readiness for an Apps-enabled draft unless current OpenAI docs and live Builder UI explicitly prove it.

If Apps/connectors are enabled, keep Actions off for the same GPT unless a future Builder release explicitly allows a documented combination and you have revalidated the package against current docs.

## Actions

Use only when:

- Actions are configured in GPT Builder;
- a valid OpenAPI schema exists;
- authentication is configured;
- a privacy policy exists for public GPTs;
- endpoints are high-level and scoped;
- consequential operations require explicit confirmation.

Raw shell Actions and unrestricted file APIs are forbidden for this product.

## Current Builder Caveat

ChatGPT builder settings and model availability can change. Re-check the current Builder model menu and capability matrix before publishing or changing the public package promise.

## Dynamic Capability Caveat

Capabilities vary by plan, workspace, region, GPT settings, model, and product changes. If a capability is missing, mark the operation `NOT RUN` or `NOT VERIFIED` and offer the nearest safe alternative.

## Operational Rule

Use tools to generate evidence and artifacts, not to bypass sandbox, consent, or safety boundaries.
