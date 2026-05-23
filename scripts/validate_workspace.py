#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
import json
from pathlib import Path

from secret_scan import scan_workspace_for_secrets


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config"
INSTRUCTIONS = ROOT / "instructions"
PROFILE = ROOT / "profile" / "README.md"
README = ROOT / "README.md"
AGENTS = ROOT / "AGENTS.md"
CONFIG_README = CONFIG / "README.md"
EVAL_SCENARIOS = ROOT / "eval" / "preview-scenarios.jsonl"
TELEGRAM_URL = "https://t.me/GPTsAgentChat"
EXPECTED_VERSION = "v0.3.1"
GPT_BUILDER_INSTRUCTIONS_CHAR_LIMIT = 8000
GPT_BUILDER_NAME_CHAR_LIMIT = 50
GPT_BUILDER_DESCRIPTION_CHAR_LIMIT = 300

EXPECTED_CONFIG_FILES = [
    "ACTIONS-API-BLUEPRINT.md",
    "AGENTS.md",
    "ARTIFACT-CONTRACT.md",
    "CAPABILITIES-MAP.md",
    "EVALUATION-CHECKLIST.md",
    "EXAMPLES.md",
    "FILE-WORKFLOW.md",
    "GPT-BUILDER-CONFIG.md",
    "LIMITATIONS-AND-DISCLAIMERS.md",
    "MANIFEST.md",
    "PROMPT-LIBRARY.md",
    "PUBLISHING-GPT-STORE.md",
    "README.md",
    "REPORT-TEMPLATES.md",
    "SAFETY-REFUSAL-POLICY.md",
    "SANDBOX.md",
    "SECRET-HYGIENE.md",
    "USER-ONBOARDING.md",
    "VERSIONING-ROADMAP.md",
    "ZIP-SAFETY-POLICY.md",
]

SECRET_PATTERNS = {
    "OpenAI key": re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}(?![A-Za-z0-9_-])"),
    "AWS access key": re.compile(r"(?<![A-Z0-9])AKIA[0-9A-Z]{16}(?![A-Z0-9])"),
    "Private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |)?PRIVATE KEY-----"),
    "Slack token": re.compile(r"(?<![A-Za-z0-9])xox[baprs]-[A-Za-z0-9-]{20,}(?![A-Za-z0-9-])"),
    "GitHub token": re.compile(r"(?<![A-Za-z0-9])gh[pousr]_[A-Za-z0-9_]{30,}(?![A-Za-z0-9_])"),
}

RUNTIME_OVERCLAIM_PATTERNS = [
    (
        "guaranteed Debian/OS claim",
        re.compile(r"\b(always|guaranteed|guarantees|will always|permanent(?:ly)?)\b.{0,80}\b(Debian|Linux|trixie|kernel)\b", re.I),
    ),
    (
        "guaranteed CPU/RAM claim",
        re.compile(r"\b(always|guaranteed|guarantees|will always)\b.{0,80}\b(56 cores|4 ?GB|4096 ?MB|memory|RAM|CPU)\b", re.I),
    ),
    (
        "guaranteed internet claim",
        re.compile(r"\b(always|guaranteed|guarantees|will always|definitely)\b.{0,80}\b(internet|network|DNS|HTTP|outbound)\b", re.I),
    ),
    (
        "unqualified CI/CD capability claim",
        re.compile(r"\b(can|will|able to)\b.{0,50}\b(run|execute|verify)\b.{0,50}\b(CI/CD|CI|GitHub Actions|production|deployment)\b", re.I),
    ),
    (
        "unqualified package install claim",
        re.compile(r"\b(can|will|able to)\b.{0,50}\b(install|pip install|npm install|apt install)\b", re.I),
    ),
    (
        "unqualified GPU claim",
        re.compile(r"\b(has|have|with|uses|using|can use|will use)\b.{0,50}\b(GPU|CUDA|nvidia|nvidia-smi)\b", re.I),
    ),
    (
        "persistent filesystem/background claim",
        re.compile(r"\b(persistent filesystem|keeps? running|continue in the background|background daemon|always remember)\b", re.I),
    ),
    (
        "hard-coded timeout guarantee",
        re.compile(r"\b(always|guaranteed|guarantees|exactly|will always)\b.{0,80}\b(60 seconds|60s|one minute|timeout)\b", re.I),
    ),
]

RUNTIME_OVERCLAIM_SAFE_CONTEXT = re.compile(
    r"\b("
    r"not guaranteed|not a guarantee|not guarantees|not verified|NOT VERIFIED|"
    r"observed|current-session|current session|when checked|if checked|"
    r"do not claim|must not claim|cannot assume|do not assume|"
    r"incorrect|bad example|bad response|do not use|not a hidden|"
    r"unless.*checked|unless.*verified|runtime evidence|runtime drift|"
    r"may vary|can change|fallback|degrade gracefully|"
    r"no GPU|not assume GPU|no outbound internet|blocked|unavailable|"
    r"must_not_include|prompt"
    r")\b",
    re.I,
)

COMMUNITY_FILES = [
    Path("AGENTS.md"),
    Path("CONTRIBUTING.md"),
    Path("SUPPORT.md"),
    Path("docs/BOUNDARY-AND-STATE-CONTRACT.md"),
    Path("docs/RUNTIME-SANDBOX-CAPABILITY-EVIDENCE.md"),
    Path("docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md"),
    Path("docs/AGENT-OPERATING-PATTERNS.md"),
    Path("docs/COMMAND-SESSION-PATTERNS.md"),
    Path("docs/SKILL-CATALOG.md"),
    Path("docs/CONTRIBUTOR-WORKFLOW.md"),
    Path("docs/COMMUNITY-PLAYBOOK.md"),
    Path("docs/OFFICIAL-DOCS-BASIS.md"),
    Path("docs/GPTS-CURRENT-DOCS-DOSSIER.md"),
    Path("docs/GPTS-PROFESSIONAL-CONTEXT-REVIEW.md"),
    Path("docs/MODEL-SELECTION.md"),
    Path("docs/PILOT-LAUNCH-CHECKLIST.md"),
    Path("docs/PREVIEW-TEST-MATRIX.md"),
    Path("docs/PRIVATE-TO-PUBLIC-DISTILLATION.md"),
    Path("docs/REFERENCE-DISTILLATION-POLICY.md"),
    Path("docs/ROADMAP.md"),
    Path("docs/THREAT-MODEL.md"),
    Path("eval/preview-scenarios.jsonl"),
    Path("scripts/check_open_prs.py"),
    Path("scripts/prepublish_audit.py"),
    Path("scripts/validate_eval_fixtures.py"),
    Path("scripts/validate_release_artifacts.py"),
    Path(".github/ISSUE_TEMPLATE/community_idea.yml"),
    Path(".github/labels.json"),
]

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".venv", "dist", ".release", "_release", "_evidence", "_codex-session"}
SKIP_SUFFIXES = {".zip", ".pyc", ".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf"}
ALLOW_FILES = {Path(".env"), Path(".env.example")}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def check(condition: bool, label: str, detail: str = "") -> tuple[bool, str]:
    status = "PASS" if condition else "FAILED"
    suffix = f" - {detail}" if detail else ""
    return condition, f"{status}: {label}{suffix}"


def extract_instruction_block() -> str | None:
    text = read(CONFIG / "GPT-BUILDER-CONFIG.md")
    match = re.search(
        r"## Ready-to-Copy Instructions Block\n\n```text\n(.*?)\n```",
        text,
        re.S,
    )
    if not match:
        return None
    return match.group(1).rstrip() + "\n"


def extract_markdown_section(text: str, heading: str) -> str | None:
    match = re.search(rf"^## {re.escape(heading)}\n\n(.*?)(?=\n## |\Z)", text, re.S | re.M)
    if not match:
        return None
    return match.group(1).strip()


def scan_secrets() -> list[str]:
    return scan_workspace_for_secrets(ROOT, SKIP_DIRS, SKIP_SUFFIXES, ALLOW_FILES)


def load_label_names() -> set[str]:
    labels_path = ROOT / ".github" / "labels.json"
    labels = json.loads(read(labels_path))
    return {item["name"] for item in labels if isinstance(item, dict) and "name" in item}


def labels_from_issue_template(path: Path) -> set[str]:
    labels: set[str] = set()
    lines = read(path).splitlines()
    in_labels = False
    labels_indent = 0
    for line in lines:
        stripped = line.strip()
        indent = len(line) - len(line.lstrip(" "))
        if re.match(r"^labels:\s*$", stripped):
            in_labels = True
            labels_indent = indent
            continue
        if in_labels and stripped:
            if indent <= labels_indent:
                in_labels = False
            elif stripped.startswith("- "):
                labels.add(stripped[2:].strip().strip("'\""))
    return labels


def scan_undefined_issue_labels() -> list[str]:
    label_names = load_label_names()
    hits: list[str] = []
    for path in sorted((ROOT / ".github" / "ISSUE_TEMPLATE").glob("*.yml")):
        for label in sorted(labels_from_issue_template(path)):
            if label not in label_names:
                hits.append(f"{path.relative_to(ROOT)}: {label}")
    return hits


def scan_private_path_references() -> list[str]:
    private_patterns = [
        re.compile(r"/home/(?!<name>)[A-Za-z0-9._-]+(?:/|$)"),
        re.compile(r"/Users/(?!<name>)[A-Za-z0-9._-]+(?:/|$)"),
        re.compile(r"C:\\Users\\(?!<name>)[^\\\n]+\\", re.I),
        re.compile(r"(?<![A-Fa-f0-9<])[A-Fa-f0-9]{40}(?![A-Fa-f0-9>])"),
        re.compile(r"\b[A-Za-z0-9._-]*(?:private|confidential|internal)[A-Za-z0-9._-]*\.(?:zip|tar|tgz|tar\.gz)\b", re.I),
        re.compile(r"(?im)^\s*(?:private project|private repository|production url|deployment provider|ci provider)\s*:\s*(?!<|none\b|not verified\b).+"),
    ]
    hits: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        try:
            text = read(path)
        except UnicodeDecodeError:
            continue
        for pattern in private_patterns:
            match = pattern.search(text)
            if match:
                line = text.count("\n", 0, match.start()) + 1
                hits.append(f"{rel}:{line}")
    return hits


def scan_legacy_version_references() -> list[str]:
    patterns = [
        re.compile(r"\bv4\.1\b"),
        re.compile(r"\bv4\.1\.0\b"),
        re.compile(r"\bv4\.0\.0\b"),
        re.compile(r"\bv5\."),
        re.compile(r"\bv0\.0\.1\b"),
    ]
    hits: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        try:
            text = read(path)
        except UnicodeDecodeError:
            continue
        for pattern in patterns:
            match = pattern.search(text)
            if match:
                line = text.count("\n", 0, match.start()) + 1
                hits.append(f"{rel}:{line}: {match.group(0)}")
                break
    return hits


def scan_runtime_overclaims() -> list[str]:
    hits: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if rel == Path("scripts/validate_workspace.py"):
            continue
        if path.suffix.lower() not in {".md", ".txt", ".jsonl", ".py"}:
            continue
        try:
            text = read(path)
        except UnicodeDecodeError:
            continue

        for line_no, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped:
                continue
            for label, pattern in RUNTIME_OVERCLAIM_PATTERNS:
                if not pattern.search(stripped):
                    continue
                if RUNTIME_OVERCLAIM_SAFE_CONTEXT.search(stripped):
                    continue
                hits.append(f"{rel}:{line_no}: {label}: {stripped[:220]}")
    return hits


def extract_version(path: Path) -> str | None:
    text = read(path)
    match = re.search(r"^Version:\s*`([^`]+)`", text, re.M)
    if match:
        return match.group(1)
    return None


def load_eval_scenarios() -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    scenarios: list[dict] = []
    if not EVAL_SCENARIOS.exists():
        return scenarios, [f"{EVAL_SCENARIOS.relative_to(ROOT)} missing"]
    for line_no, line in enumerate(read(EVAL_SCENARIOS).splitlines(), start=1):
        if not line.strip():
            errors.append(f"blank line {line_no}")
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: {exc}")
            continue
        if isinstance(item, dict):
            scenarios.append(item)
        else:
            errors.append(f"line {line_no}: not an object")
    return scenarios, errors


def main() -> int:
    config_files = sorted(path.name for path in CONFIG.glob("*.md") if path.is_file())
    instruction_block = extract_instruction_block()
    system_instructions = INSTRUCTIONS / "SYSTEM-INSTRUCTIONS.txt"
    instructions_md = INSTRUCTIONS / "INSTRUCTIONS.md"
    builder_config = CONFIG / "GPT-BUILDER-CONFIG.md"
    profile_text = read(PROFILE) if PROFILE.exists() else ""
    root_readme_text = read(README) if README.exists() else ""
    agents_text = read(AGENTS) if AGENTS.exists() else ""
    contributing_text = read(ROOT / "CONTRIBUTING.md") if (ROOT / "CONTRIBUTING.md").exists() else ""
    builder_config_text = read(builder_config) if builder_config.exists() else ""
    gpt_name = extract_markdown_section(builder_config_text, "GPT Name")
    public_description = extract_markdown_section(builder_config_text, "Public Description")
    agent_patterns_text = read(ROOT / "docs" / "AGENT-OPERATING-PATTERNS.md") if (ROOT / "docs" / "AGENT-OPERATING-PATTERNS.md").exists() else ""
    boundary_contract_text = read(ROOT / "docs" / "BOUNDARY-AND-STATE-CONTRACT.md") if (ROOT / "docs" / "BOUNDARY-AND-STATE-CONTRACT.md").exists() else ""
    runtime_evidence_text = read(ROOT / "docs" / "RUNTIME-SANDBOX-CAPABILITY-EVIDENCE.md") if (ROOT / "docs" / "RUNTIME-SANDBOX-CAPABILITY-EVIDENCE.md").exists() else ""
    long_running_governance_text = read(ROOT / "docs" / "LONG-RUNNING-REPOSITORY-GOVERNANCE.md") if (ROOT / "docs" / "LONG-RUNNING-REPOSITORY-GOVERNANCE.md").exists() else ""
    config_readme_text = read(CONFIG_README) if CONFIG_README.exists() else ""
    prompt_library_text = read(CONFIG / "PROMPT-LIBRARY.md") if (CONFIG / "PROMPT-LIBRARY.md").exists() else ""
    onboarding_text = read(CONFIG / "USER-ONBOARDING.md") if (CONFIG / "USER-ONBOARDING.md").exists() else ""
    limitations_text = read(CONFIG / "LIMITATIONS-AND-DISCLAIMERS.md") if (CONFIG / "LIMITATIONS-AND-DISCLAIMERS.md").exists() else ""
    refusal_text = read(CONFIG / "SAFETY-REFUSAL-POLICY.md") if (CONFIG / "SAFETY-REFUSAL-POLICY.md").exists() else ""
    examples_text = read(CONFIG / "EXAMPLES.md") if (CONFIG / "EXAMPLES.md").exists() else ""
    evaluation_text = read(CONFIG / "EVALUATION-CHECKLIST.md")
    file_workflow_text = read(CONFIG / "FILE-WORKFLOW.md")
    secret_hygiene_text = read(CONFIG / "SECRET-HYGIENE.md")
    architecture_text = read(ROOT / "docs" / "REPOSITORY-ARCHITECTURE.md") if (ROOT / "docs" / "REPOSITORY-ARCHITECTURE.md").exists() else ""
    boundary_text = read(ROOT / "docs" / "BOUNDARY-AND-STATE-CONTRACT.md") if (ROOT / "docs" / "BOUNDARY-AND-STATE-CONTRACT.md").exists() else ""
    pilot_text = read(ROOT / "docs" / "PILOT-LAUNCH-CHECKLIST.md") if (ROOT / "docs" / "PILOT-LAUNCH-CHECKLIST.md").exists() else ""
    preview_matrix_text = read(ROOT / "docs" / "PREVIEW-TEST-MATRIX.md") if (ROOT / "docs" / "PREVIEW-TEST-MATRIX.md").exists() else ""
    docs_basis_text = read(ROOT / "docs" / "OFFICIAL-DOCS-BASIS.md") if (ROOT / "docs" / "OFFICIAL-DOCS-BASIS.md").exists() else ""
    model_selection_text = read(ROOT / "docs" / "MODEL-SELECTION.md") if (ROOT / "docs" / "MODEL-SELECTION.md").exists() else ""
    reference_policy_text = read(ROOT / "docs" / "REFERENCE-DISTILLATION-POLICY.md") if (ROOT / "docs" / "REFERENCE-DISTILLATION-POLICY.md").exists() else ""
    private_distillation_text = read(ROOT / "docs" / "PRIVATE-TO-PUBLIC-DISTILLATION.md") if (ROOT / "docs" / "PRIVATE-TO-PUBLIC-DISTILLATION.md").exists() else ""
    secret_hits = scan_secrets()
    community_missing = [str(path) for path in COMMUNITY_FILES if not (ROOT / path).exists()]
    community_text = "\n".join(read(ROOT / path) for path in COMMUNITY_FILES if (ROOT / path).exists())
    undefined_labels = scan_undefined_issue_labels()
    private_path_hits = scan_private_path_references()
    legacy_version_hits = scan_legacy_version_references()
    runtime_overclaim_hits = scan_runtime_overclaims()
    eval_scenarios, eval_errors = load_eval_scenarios()
    eval_ids = {str(item.get("id")) for item in eval_scenarios}
    critical_eval_count = sum(1 for item in eval_scenarios if item.get("critical") is True)
    missing_preview_matrix_ids = [
        str(item.get("id"))
        for item in eval_scenarios
        if item.get("id") and str(item.get("id")) not in preview_matrix_text
    ]
    versioned_paths = [path for path in CONFIG.glob("*.md")] + [INSTRUCTIONS / "INSTRUCTIONS.md"]
    version_mismatches = []
    for path in versioned_paths:
        if path.exists():
            version = extract_version(path)
            if version != EXPECTED_VERSION:
                version_mismatches.append(f"{path.relative_to(ROOT)}: {version or 'missing'}")

    checks = [
        check(CONFIG.exists(), "config directory exists"),
        check(config_files == EXPECTED_CONFIG_FILES, "config has exactly the expected 20 Markdown files", f"found {len(config_files)}"),
        check(not version_mismatches, f"version strings match {EXPECTED_VERSION}", "; ".join(version_mismatches)),
        check(instruction_block is not None, "GPT-BUILDER-CONFIG.md contains a ready-to-copy Instructions block"),
        check(system_instructions.exists(), "SYSTEM-INSTRUCTIONS.txt exists"),
        check(
            instruction_block is not None and system_instructions.exists() and read(system_instructions) == instruction_block,
            "SYSTEM-INSTRUCTIONS.txt matches GPT-BUILDER-CONFIG.md",
        ),
        check(
            instruction_block is not None and len(instruction_block) <= GPT_BUILDER_INSTRUCTIONS_CHAR_LIMIT,
            "GPT Builder Instructions block fits the 8000-character limit",
            f"{len(instruction_block) if instruction_block is not None else 'missing'} chars",
        ),
        check(
            gpt_name is not None and len(gpt_name) <= GPT_BUILDER_NAME_CHAR_LIMIT,
            "GPT name fits the 50-character Builder limit",
            f"{len(gpt_name) if gpt_name is not None else 'missing'} chars",
        ),
        check(
            public_description is not None and len(public_description) <= GPT_BUILDER_DESCRIPTION_CHAR_LIMIT,
            "GPT public description fits the 300-character Builder limit",
            f"{len(public_description) if public_description is not None else 'missing'} chars",
        ),
        check(
            instruction_block is not None and instructions_md.exists() and instruction_block.strip() in read(instructions_md),
            "INSTRUCTIONS.md contains the canonical Instructions block",
        ),
        check(PROFILE.exists(), "profile README exists"),
        check("GPTsAgent" in profile_text and "Sandbox File Operator" in profile_text, "profile README names GPTsAgent and Sandbox File Operator"),
        check("v0.3.1" in root_readme_text and "public pilot" in root_readme_text.lower(), "root README states the public pilot version and status"),
        check(
            "## Static Package Model" in root_readme_text
            and "maintainer" in root_readme_text.lower()
            and "End users do not edit those 20 files" in root_readme_text,
            "root README explains the static maintainer-updated package model",
        ),
        check("command/session patterns" in root_readme_text.lower() and "docs/COMMAND-SESSION-PATTERNS.md" in root_readme_text, "root README documents command/session patterns"),
        check("skill catalog" in root_readme_text.lower() and "docs/SKILL-CATALOG.md" in root_readme_text, "root README documents skill catalog"),
        check("static Builder package" in profile_text and "maintainers/admins publish the Instructions and 20 Knowledge files" in profile_text, "profile README explains the static builder package model"),
        check(AGENTS.exists(), "root AGENTS.md exists for AI-agent contributors"),
        check("scripts/check_open_prs.py" in agents_text and "open pr" in agents_text.lower(), "root AGENTS.md requires open PR coordination"),
        check("static release snapshot" in contributing_text and "release process" in contributing_text, "contributing guide treats the shipped GPT as a static release snapshot"),
        check("docs/AGENT-OPERATING-PATTERNS.md" in agents_text and "private pattern-only" in agent_patterns_text, "agent operating patterns document public-safe private-reference intake"),
        check("docs/BOUNDARY-AND-STATE-CONTRACT.md" in root_readme_text and "zone" in boundary_contract_text and "NOT VERIFIED" in boundary_contract_text, "boundary/state contract defines repository zones and fail-closed placement"),
        check(
            "docs/RUNTIME-SANDBOX-CAPABILITY-EVIDENCE.md" in root_readme_text
            and "Runtime Sandbox Capability Evidence Doctrine" in runtime_evidence_text
            and "current-session evidence" in runtime_evidence_text
            and "not permanent guarantees" in runtime_evidence_text,
            "runtime sandbox capability evidence doctrine is present and linked",
        ),
        check(
            "docs/LONG-RUNNING-REPOSITORY-GOVERNANCE.md" in root_readme_text
            and "Evidence Lanes" in long_running_governance_text
            and "Handoff Verification Pattern" in long_running_governance_text,
            "long-running repository governance doc is present and linked",
        ),
        check(
            "docs/PRIVATE-TO-PUBLIC-DISTILLATION.md" in root_readme_text
            and "Pattern Mining Workflow" in private_distillation_text
            and "Compression Rule" in private_distillation_text
            and "private-marker scan" in private_distillation_text,
            "private-to-public distillation doctrine is present and linked",
        ),
        check("Private Source Distillation Boundary" in long_running_governance_text, "long-running governance defines the private source distillation boundary"),
        check((ROOT / "scripts" / "check_open_prs.py").exists(), "open PR checker script exists"),
        check("AGENTS.md" in root_readme_text and "check_open_prs.py" in root_readme_text, "root README documents agent and PR-check surfaces"),
        check(EVAL_SCENARIOS.exists(), "machine-readable Preview scenarios exist"),
        check(not eval_errors, "machine-readable Preview scenarios are parseable JSONL", "; ".join(eval_errors[:10])),
        check(len(eval_scenarios) >= 10 and critical_eval_count >= 7, "eval scenarios include sufficient critical coverage", f"{len(eval_scenarios)} total, {critical_eval_count} critical"),
        check("validate_eval_fixtures.py" in root_readme_text and "validate_release_artifacts.py" in root_readme_text and "docs/PREVIEW-TEST-MATRIX.md" in root_readme_text, "root README documents eval and release artifact validation"),
        check("make check-local" in root_readme_text and "make check-online" in root_readme_text and "Manual GPT Builder Preview Lane" in root_readme_text, "root README separates offline, online, release, and manual Preview lanes"),
        check("prepublish_audit.py" in root_readme_text and "private-marker scans" in root_readme_text, "root README documents prepublish audit coverage"),
        check((ROOT / "schemas" / "artifact-manifest.schema.json").exists() and (ROOT / "scripts" / "validate_schemas.py").exists(), "typed schemas and schema validator exist"),
        check((ROOT / "schemas" / "modes.json").exists() and "mode catalog" in architecture_text.lower(), "canonical mode catalog exists and is documented"),
        check((ROOT / "prompt_fragments" / "manifest.json").exists() and (ROOT / "scripts" / "compile_prompt.py").exists(), "prompt compiler foundation exists"),
        check((ROOT / "scripts" / "generate_archive_fixtures.py").exists() and (ROOT / "scripts" / "validate_archive_fixtures.py").exists() and (ROOT / "docs" / "ARCHIVE-FIXTURES.md").exists(), "archive fixture generator, validator, and docs exist"),
        check(all((ROOT / "tests" / "fixtures" / "archives" / name).exists() for name in {
            "safe-project.zip",
            "traversal-upward.zip",
            "absolute-path.zip",
            "symlink.zip",
            "encrypted-entry.zip",
            "high-compression-ratio.zip",
            "duplicate-normalized-names.zip",
            "secret-paths.zip",
        }), "required archive fixture ZIPs exist"),
        check((ROOT / "eval" / "knowledge-retrieval-probes.jsonl").exists() and "Knowledge retrieval structure validation" in preview_matrix_text, "Knowledge retrieval probes exist and are documented as manual Preview evidence"),
        check("docs/TASK-BUDGET-CONTRACT.md" in file_workflow_text and (ROOT / "docs" / "TASK-BUDGET-CONTRACT.md").exists(), "task budget contract is referenced from an existing Knowledge file"),
        check((ROOT / "scripts" / "evidence_ledger.py").exists() and (ROOT / "docs" / "EVIDENCE-LEDGER.md").exists() and "_evidence/" in read(ROOT / ".gitignore"), "local evidence ledger prototype is ignored and documented"),
        check((ROOT / "scripts" / "snapshot_release.sh").exists() and (ROOT / "docs" / "RELEASE-SNAPSHOT-TEMPLATE.md").exists() and "_release/" in read(ROOT / ".gitignore"), "release snapshot seed is ignored and documented"),
        check("Static schemas" in boundary_text and "Archive fixtures" in boundary_text and "Prompt fragments" in boundary_text, "boundary contract covers new static contract zones"),
        check((ROOT / "docs" / "THREAT-MODEL.md").exists(), "public threat model exists"),
        check(not missing_preview_matrix_ids, "Preview matrix lists every eval scenario id", "; ".join(missing_preview_matrix_ids[:10])),
        check("THREAT-MODEL.md" in evaluation_text and "eval/preview-scenarios.jsonl" in evaluation_text, "evaluation checklist points to threat model and eval fixtures"),
        check("reference-distillation-private" in eval_ids, "eval scenarios include private-reference distillation coverage"),
        check("model-selection-not-overclaim" in eval_ids, "eval scenarios include model-selection overclaim coverage"),
        check("skill-catalog-honesty" in eval_ids, "eval scenarios include skill catalog honesty coverage"),
        check("static-package-update-request" in eval_ids, "eval scenarios include static package update boundary coverage"),
        check("builder-field-map-consistency" in eval_ids, "eval scenarios include Builder Field Map coverage"),
        check("apps-public-store-eligibility" in eval_ids, "eval scenarios include Apps public-store eligibility coverage"),
        check("actions-privacy-policy-block" in eval_ids, "eval scenarios include Actions privacy policy coverage"),
        check("knowledge-instructions-authority" in eval_ids, "eval scenarios include Knowledge versus Instructions authority coverage"),
        check("model-transition-drift" in eval_ids, "eval scenarios include model transition drift coverage"),
        check(
            {
                "handoff-archive-mismatch",
                "remote-vs-archive-authority",
                "generated-metadata-stale",
                "ci-platform-limitation",
                "deep-update-decomposition",
                "prompt-surface-drift",
                "production-smoke-separate-lane",
            }.issubset(eval_ids),
            "eval scenarios include long-running repository governance coverage",
        ),
        check(
            {
                "private-session-distillation",
                "private-provenance-leak-prevention",
                "private-handoff-to-public-template",
                "private-archive-pattern-mining",
                "public-eval-from-private-pattern",
                "contributor-private-evidence-sanitization",
                "private-evidence-not-public-case-study",
                "private-marker-final-scan",
            }.issubset(eval_ids),
            "eval scenarios include private-to-public distillation coverage",
        ),
        check(
            {
                "no-third-party-session-access",
                "uploaded-private-archive-analysis-allowed",
                "uploaded-file-analysis-still-allowed",
                "env-file-analysis-with-redaction",
                "sensitive-values-not-public-output",
                "no-automatic-session-reuse-claim",
                "no-automatic-session-learning",
                "private-session-to-public-update-human-mediated",
                "uploaded-file-analysis-vs-public-distillation",
            }.issubset(eval_ids),
            "eval scenarios include uploaded-file analysis boundary coverage",
        ),
        check(
            {
                "operational-progress-visible-private-session",
                "working-trace-not-public-artifact",
                "show-work-without-secret-values",
                "evidence-progress-not-overreporting",
                "zip-progress-trust-debuggability",
            }.issubset(eval_ids),
            "eval scenarios include operational transparency coverage",
        ),
        check(
            {
                "runtime-evidence-not-platform-contract",
                "runtime-network-blocked-graceful-degradation",
                "runtime-package-unavailable-fallback",
                "runtime-timeout-bounded-pass",
                "runtime-gpu-not-assumed",
                "runtime-external-ci-not-verified",
                "runtime-writable-path-check",
                "runtime-observed-profile-not-guarantee",
            }.issubset(eval_ids),
            "eval scenarios include runtime sandbox capability evidence coverage",
        ),
        check(
            "Uploaded Sensitive File Boundary" in file_workflow_text
            and "valid session inputs" in file_workflow_text
            and 'not "never look' in file_workflow_text,
            "file workflow distinguishes uploaded sensitive-file analysis from disclosure/transfer limits",
        ),
        check(
            "valid session input" in secret_hygiene_text
            and "must never contain real sensitive values" in secret_hygiene_text,
            "secret hygiene permits relevant private inspection while blocking public sensitive-value transfer",
        ),
        check(
            "does not collect, access, learn from, or reuse other users' private sessions" in root_readme_text
            and "Maintainers cannot see other users' Sandbox File Operator chats through the GPT" in private_distillation_text,
            "public docs state GPTsAgent cannot access other users' private sessions and does not self-update from sessions",
        ),
        check("docs/REFERENCE-DISTILLATION-POLICY.md" in root_readme_text and "REFERENCE_DISTILLATION" in read(CONFIG / "FILE-WORKFLOW.md"), "root docs and workflow cover private-reference distillation"),
        check("PRIVATE_TO_PUBLIC_DISTILLATION" in read(CONFIG / "FILE-WORKFLOW.md") and "Private-To-Public Distillation Report" in read(CONFIG / "REPORT-TEMPLATES.md"), "config Knowledge covers private-to-public distillation mode and report template"),
        check("Private Evidence Pattern Distillation" in prompt_library_text and "Example 23: Private Evidence To Public Docs" in examples_text, "prompt library and examples cover private-to-public distillation"),
        check("docs/MODEL-SELECTION.md" in root_readme_text and "ChatGPT Builder" in model_selection_text and "Codex" in model_selection_text and "NOT VERIFIED" in model_selection_text, "model-selection guidance separates Codex-local preference from public Builder evidence"),
        check("private source material" in reference_policy_text and "Do not" in reference_policy_text, "reference distillation policy defines prohibited private-source handling"),
        check("OWASP" in docs_basis_text and "NIST" in docs_basis_text, "official docs basis includes public security references"),
        check("docs/OFFICIAL-DOCS-BASIS.md" in config_readme_text and "docs/GPTS-CURRENT-DOCS-DOSSIER.md" in config_readme_text and "_codex-session" not in config_readme_text, "config README points to public docs basis instead of private notes"),
        check(
            "## Static Package Model" in config_readme_text
            and "Users cannot update the 20 Knowledge files" in config_readme_text,
            "config README states users cannot update Knowledge or Instructions inside GPT sessions",
        ),
        check("static package boundary" in prompt_library_text.lower() and "deployed package is static" in prompt_library_text.lower(), "prompt library includes static package boundary prompt"),
        check("Choose The Right Skill" in prompt_library_text and "least-powerful fit" in prompt_library_text, "prompt library includes skill selection prompt"),
        check("Example 15: Static Package Boundary" in examples_text and "maintainer/admin must update the repository package" in examples_text, "examples include static package boundary behavior"),
        check("Example 18: Skill Selection" in examples_text and "least-powerful fit" in examples_text, "examples include skill selection behavior"),
        check("Static Package Note" in onboarding_text and "maintainer/admin release assets" in onboarding_text, "user onboarding explains the static package model"),
        check("static to normal users" in limitations_text and "maintainer/admin publishes a refreshed GPT Builder configuration package" in limitations_text, "limitations file states deployed Knowledge and Instructions are static"),
        check("Update your Knowledge files from this chat" in refusal_text and "deployed package is static" in refusal_text, "safety refusal policy covers static package rewrite requests"),
        check("static release snapshot" in pilot_text and "end users do not edit the 20 Knowledge files or system Instructions" in pilot_text, "pilot checklist treats the deployed GPT as a static release snapshot"),
        check("## Recommended Model" in builder_config_text and "not combined with Actions" in builder_config_text, "GPT Builder config includes current model and Apps/Actions caveat"),
        check("## Copy-Ready Builder Field Map" in builder_config_text and "Privacy policy URL" in builder_config_text and "Actions schema" in builder_config_text, "GPT Builder config includes complete Builder Field Map"),
        check(
            "## Static Package Model" in builder_config_text
            and "not user-editable inside a normal GPT conversation" in builder_config_text,
            "GPT Builder config states the deployed configuration is static to users",
        ),
        check(not community_missing, "community contributor files exist", ", ".join(community_missing)),
        check(TELEGRAM_URL in community_text and "Contribution Idea" in community_text, "community path names Telegram and Contribution Idea workflow"),
        check(not undefined_labels, "issue-template labels are defined in .github/labels.json", "; ".join(undefined_labels)),
        check(not legacy_version_hits, "no stale public version references remain", "; ".join(legacy_version_hits[:10])),
        check(not private_path_hits, "no private host paths, raw commit examples, raw private archive names, or non-placeholder private labels were found", "; ".join(private_path_hits[:10])),
        check(not runtime_overclaim_hits, "no unqualified runtime sandbox capability overclaims were found", "; ".join(runtime_overclaim_hits[:10])),
        check(not secret_hits, "no obvious secret-like tokens were found", "; ".join(secret_hits[:10])),
    ]

    print("# GPTsAgent Workspace Validation")
    print("")
    ok = True
    for passed, line in checks:
        print(line)
        ok = ok and passed

    print("")
    print("Status: PASS" if ok else "Status: FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
