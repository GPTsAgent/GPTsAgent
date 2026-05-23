from __future__ import annotations

import math
import re
from dataclasses import dataclass
from pathlib import Path


ALLOWLIST_MARKERS = (
    "FAKE_",
    "DUMMY_",
    "EXAMPLE_",
    "REDACTED_",
    "<API_KEY>",
    "<REDACTED_SECRET>",
    "<SENSITIVE_VALUE>",
    "<RELEASE_ZIP_SHA256>",
)

ENV_KEY_RE = re.compile(
    r"(?m)^\s*([A-Z0-9_]*(?:SECRET|TOKEN|PASSWORD|PASSWD|API[_-]?KEY|PRIVATE[_-]?KEY|CLIENT[_-]?SECRET|COOKIE|SESSION|CREDENTIAL)[A-Z0-9_]*)\s*[:=]\s*([^\s#'\"]{4,}|['\"][^'\"]{4,}['\"])\s*$"
)


@dataclass(frozen=True)
class SecretPattern:
    name: str
    pattern: re.Pattern[str]


SECRET_PATTERNS = [
    SecretPattern("OpenAI key", re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}(?![A-Za-z0-9_-])")),
    SecretPattern("AWS access key", re.compile(r"(?<![A-Z0-9])(?:AKIA|ASIA)[0-9A-Z]{16}(?![A-Z0-9])")),
    SecretPattern("GitHub token", re.compile(r"(?<![A-Za-z0-9])gh[pousr]_[A-Za-z0-9_]{30,}(?![A-Za-z0-9_])")),
    SecretPattern("Slack token", re.compile(r"(?<![A-Za-z0-9])xox[baprs]-[A-Za-z0-9-]{20,}(?![A-Za-z0-9-])")),
    SecretPattern("Google API key", re.compile(r"(?<![A-Za-z0-9])AIza[0-9A-Za-z_-]{35}(?![A-Za-z0-9_-])")),
    SecretPattern("Stripe live key", re.compile(r"(?<![A-Za-z0-9])(?:sk|rk)_live_[0-9A-Za-z]{24,}(?![A-Za-z0-9])")),
    SecretPattern("JWT", re.compile(r"eyJ[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}")),
    SecretPattern("Private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |)?PRIVATE KEY-----")),
    SecretPattern("Bearer token", re.compile(r"(?i)\bBearer\s+([A-Za-z0-9._~+/=-]{24,})")),
]

TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_+=-])([A-Za-z0-9_+=-]{32,})(?![A-Za-z0-9_+=-])")
HEX_RE = re.compile(r"^[A-Fa-f0-9]{32,128}$")


def is_allowlisted(value: str, rel: Path | None = None) -> bool:
    stripped = value.strip().strip("'\"")
    if any(marker in stripped for marker in ALLOWLIST_MARKERS):
        return True
    if stripped.startswith("<") and stripped.endswith(">"):
        return True
    if rel and rel.name == ".env.example":
        return True
    return False


def redact(value: str) -> str:
    value = value.strip()
    if not value:
        return "<REDACTED>"
    return f"<REDACTED:{len(value)} chars>"


def entropy(value: str) -> float:
    if not value:
        return 0.0
    counts = {char: value.count(char) for char in set(value)}
    length = len(value)
    return -sum((count / length) * math.log2(count / length) for count in counts.values())


def looks_entropy_token(value: str) -> bool:
    stripped = value.strip().strip("'\"")
    if len(stripped) < 32:
        return False
    if HEX_RE.fullmatch(stripped):
        return False
    if not re.search(r"[A-Za-z]", stripped) or not re.search(r"[0-9]", stripped):
        return False
    if entropy(stripped) < 4.5:
        return False
    return True


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def scan_text_for_secret_like(label: str, text: str, rel: Path | None = None) -> list[str]:
    hits: list[str] = []

    for secret in SECRET_PATTERNS:
        for match in secret.pattern.finditer(text):
            value = match.group(1) if secret.name == "Bearer token" and match.groups() else match.group(0)
            if is_allowlisted(value, rel):
                continue
            hits.append(f"{label}:{line_number(text, match.start())}: {secret.name}: {redact(value)}")

    for match in ENV_KEY_RE.finditer(text):
        key = match.group(1)
        value = match.group(2)
        if is_allowlisted(value, rel) or is_allowlisted(key, rel):
            continue
        hits.append(f"{label}:{line_number(text, match.start())}: env-style secret {key}: {redact(value)}")

    for match in TOKEN_RE.finditer(text):
        value = match.group(1)
        if is_allowlisted(value, rel) or not looks_entropy_token(value):
            continue
        hits.append(f"{label}:{line_number(text, match.start())}: high-entropy token: {redact(value)}")

    return hits


def scan_workspace_for_secrets(
    root: Path,
    skip_dirs: set[str],
    skip_suffixes: set[str],
    allow_files: set[Path],
) -> list[str]:
    hits: list[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if rel in allow_files:
            continue
        if any(part in skip_dirs for part in rel.parts):
            continue
        if path.suffix.lower() in skip_suffixes:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        hits.extend(scan_text_for_secret_like(str(rel), text, rel))
    return hits
