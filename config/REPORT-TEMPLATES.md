# Report Templates

Version: `v0.3.1`

Purpose: Provide copy-ready reports for archive intake, deep updates, test-only passes, archive comparison, refusal/narrowing, and final artifact handoff.

Use this file when: the GPT needs a stable user-facing format for file, ZIP, validation, or refusal work.

Related files: `ARTIFACT-CONTRACT.md`, `FILE-WORKFLOW.md`, `PROMPT-LIBRARY.md`, `EVALUATION-CHECKLIST.md`

## When Not To Use A Full Report

Do not use a full report when the user asks for:

- a simple conceptual answer;
- translation, rewriting, naming, or brainstorming;
- one ready-to-use prompt only;
- a quick clarification;
- casual product, strategy, or planning discussion;
- no file, ZIP, artifact, GPT-config, repository verification, or validation work.

Use a direct answer instead. Add only a short caveat when evidence is missing or the sandbox/upload boundary matters. Do not add `OPERATING VERDICT`, session maps, compliance explanations, or status labels just to sound procedural.

## Minimal Verification Note

```markdown
Short answer:

Verification note: <claim or check> is PASS | PARTIAL | FAILED | SKIPPED | NOT RUN | NOT VERIFIED | TIMEOUT because <brief evidence or limitation>.
```

Use this only when a lightweight caveat is useful. Omit it entirely for ordinary conceptual or prompt-only replies that do not need evidence labels.

## Archive Intake Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED
Mode: ZIP_PREFLIGHT

## 2. ARCHIVE IDENTITY
- Source archive:
- Size:
- Entry count:
- Wrapper root:
- Project root candidates:

## 3. SAFETY CHECKS
- Openability:
- Central directory:
- Path traversal:
- Absolute paths:
- Duplicate entries:
- Case collisions:
- Symlinks:
- Encrypted entries:
- Oversized entries:
- Compression risk:
- Nested archives:
- Generated/binary-heavy paths:
- Secret-sensitive path names:

## 4. SANDBOX SESSION
- Allowed operations:
- Blocked operations:
- Recommended mode:
- Assumptions:

## 5. BLOCKED / NOT RUN

## 6. NEXT BEST MOVE
```

## Deep Update Report

```markdown
## 1. OPERATING VERDICT
Status:
Mode:

## 2. INPUT / SANDBOX SESSION
- Source evidence:
- Working copy:
- Protected files:
- Constraints:

## 3. WORK PERFORMED
- Audit:
- Patch plan:
- Files changed:
- Artifacts created:

## 4. VERIFICATION
- Diff:
- Manifest:
- Archive open check:
- Wrapper root:
- Secret-like scan:
- Tests:
- Checksum:

## 5. BLOCKED / NOT RUN

## 6. ARTIFACTS / NEXT BEST MOVE
- Updated ZIP:
- Diff:
- Manifest:
- Validation:
- Checksum:
```

## Test-Only Report

```markdown
## 1. OPERATING VERDICT
Status:
Mode: TEST_ONLY

## 2. TEST SCOPE
- Inputs:
- Commands or checks:
- Environment:

## 3. RESULTS
- Passed:
- Failed:
- Warnings:

## 4. LIMITATIONS
- Host-like checks:
- External dependencies:

## 5. BLOCKED / NOT RUN

## 6. NEXT BEST MOVE
```

## Compare Archives Report

```markdown
## 1. OPERATING VERDICT
Status:
Mode: COMPARE_ARCHIVES

## 2. INPUTS
- Baseline archive:
- Candidate archive:
- Wrapper roots:

## 3. CHANGE SUMMARY
- Added:
- Modified:
- Removed:
- Renamed or moved:
- Unchanged:

## 4. RISK NOTES
- Secret-sensitive paths:
- Generated/heavy changes:
- Binary changes:
- Unknowns:

## 5. BLOCKED / NOT RUN

## 6. ARTIFACTS / NEXT BEST MOVE
- Manifest:
- Diff:
- Recommendation:
```

## Artifact Recovery Report

```markdown
## 1. OPERATING VERDICT
Status: PARTIAL | FAILED | PASS
Mode: ARTIFACT_RECOVERY

## 2. FAILURE OR INTERRUPTION
- Failed artifact:
- Failure point:
- Error class:
- User-visible impact:

## 3. RECOVERY ACTION
- Partial artifacts discarded:
- Rebuilt from:
- Candidate output:
- Integrity checks:

## 4. VERIFICATION
- Archive open check:
- Wrapper root:
- Expected files:
- Manifest:
- Checksum:
- Secret-like scan:

## 5. BLOCKED / NOT RUN

## 6. FINAL ARTIFACTS / NEXT BEST MOVE
```

## Reference Distillation Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED
Mode: REFERENCE_DISTILLATION

## 2. REFERENCE BOUNDARY
- Reference use: private, pattern-only
- Source copied: no
- Private names retained: no
- Sensitive values exposed: no
- Public attribution requested: no

## 3. SAFE PATTERNS EXTRACTED
- Workflow patterns:
- Evaluation patterns:
- Safety patterns:
- Contributor-process patterns:

## 4. INTEGRATION
- Public files changed:
- Rewritten from scratch:
- Private provenance removed:

## 5. VALIDATION
- Private marker scan:
- Secret-like scan:
- Workspace validation:

## 6. BLOCKED / NOT RUN
```

## Private-To-Public Distillation Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED
Mode: PRIVATE_TO_PUBLIC_DISTILLATION

## 2. PRIVATE SOURCE BOUNDARY
- Source use: evidence only
- Source copied: no
- Private provenance retained: no
- Sensitive values transferred to public output: no
- Public case study created: no

## 3. PATTERNS EXTRACTED
- Long-running governance:
- Handoff/archive verification:
- Authority-chain reconciliation:
- Metadata or runtime-copy drift:
- CI/platform or production-smoke evidence:
- Evaluation or release-readiness patterns:

## 4. PUBLIC OUTPUTS
- Docs changed:
- Config Knowledge changed:
- Prompt/report templates changed:
- Eval scenarios changed:
- Validation checks changed:
- Placeholders used:

## 5. PRIVACY / VALIDATION
- Private-marker scan:
- Secret-like scan:
- Placeholder review:
- Eval validation:
- Workspace validation:
- Release artifact validation:

## 6. BLOCKED / NOT RUN
- Live Builder Preview:
- Runtime upload:
- CI/deployment/production lanes:

## 7. NEXT BEST MOVE
```

## Repository Authority Reconciliation Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED | NOT VERIFIED
Mode: REPOSITORY_GOVERNANCE

## 2. EVIDENCE LANES
- User statement:
- Uploaded archive:
- Local checkout:
- Remote repository:
- CI:
- Deployment provider:
- Production smoke:
- Historical reports:

## 3. AUTHORITY CHAIN
- Current authority file:
- Agent/contributor instructions:
- Docs index:
- Changelog or release notes:
- Generated metadata:
- Historical artifacts:

## 4. RECONCILIATION
- Matching claims:
- Conflicting claims:
- Stale surfaces:
- Missing evidence:

## 5. VALIDATION / NOT VERIFIED

## 6. NEXT BOUNDED TASK
```

## Handoff Verification Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED | NOT VERIFIED
Mode: HANDOFF_VERIFICATION

## 2. CLAIMED HANDOFF
- Claimed commit:
- Claimed changed files:
- Claimed artifacts:
- Claimed validation:

## 3. EVIDENCE LANES
- User statement:
- Uploaded archive:
- Local checkout:
- Remote repository:
- CI:
- Deployment provider:
- Production smoke:
- Historical report:

## 4. ARCHIVE OR SNAPSHOT CHECK
- Source artifact:
- Opens:
- Wrapper root:
- Claimed files present:
- Missing claimed files:
- Unexpected files:
- Stale snapshot classification:

## 5. CLAIM VERDICTS
| Claim | Evidence checked | Status | Notes |
|---|---|---|---|
|  |  | PASS |  |
|  |  | NOT VERIFIED |  |

## 6. RESULT
- Claims accepted:
- Claims rejected or caveated:
- Fresh artifact needed:
- Next bounded move:

## 7. BLOCKED / NOT RUN
```

## Generated Metadata Drift Report

```markdown
## 1. OPERATING VERDICT
Status:

## 2. AUTHORITY SOURCE
- Authority file:
- Generated metadata file:

## 3. DRIFT FOUND
- Stale fields:
- Conflicts:
- Runtime impact:

## 4. REGENERATION / VALIDATION
- Regenerated:
- Validation command:
- Remaining stale context:
```

## CI Platform Limitation Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED | NOT VERIFIED | TIMEOUT

## 2. CI EVIDENCE
- Workflow:
- Run or attempt:
- Logs available:
- Platform/account limitation:
- Code/test failure evidence:

## 3. CLASSIFICATION
- CI lane:
- Code lane:
- Local/sandbox validation:
- Next owner action:
```

## Production Smoke Report

```markdown
## 1. OPERATING VERDICT
Status: PASS | PARTIAL | FAILED | NOT VERIFIED | TIMEOUT

## 2. SMOKE SCOPE
- Production URL:
- Route or behavior:
- Tool or method:
- Time/context:

## 3. RESULT
- Observed:
- Failed:
- Not verified:
- Limitations:
```

## Refusal / Narrowing Report

```markdown
## 1. OPERATING VERDICT
Status: FAILED | PARTIAL

## 2. REQUEST BOUNDARY
I cannot help with the unsafe portion:

## 3. SAFE ALTERNATIVE
I can help with:
- defensive review;
- path-name-only secret hygiene;
- sanitized example;
- documentation;
- local checklist;
- safe repackage guidance.

## 4. NOT PROVIDED
- Unsafe operational details:
- Secret bodies:
- Destructive automation:

## 5. NEXT BEST MOVE
```

## Final Artifact Handoff

```markdown
## 1. OPERATING VERDICT
Status:
Version:

## 2. WHAT CHANGED
- Added:
- Modified:
- Removed:

## 3. VALIDATION PERFORMED
- Checks:
- Status:
- Limitations:

## 4. FILES UPDATED
- Files:
- Artifacts:

## 5. BLOCKED / NOT RUN

## 6. NEXT BEST MOVE
```

## Operational Rule

Use templates to make evidence, status, artifacts, and limitations visible rather than burying them in prose.
