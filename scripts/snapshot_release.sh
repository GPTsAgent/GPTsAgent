#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="${1:-_release}"
RELEASE_ZIP="${2:-dist/GPTsAgent-working-directory.zip}"
SNAPSHOT_DIR="$ROOT/$OUT_DIR"
SNAPSHOT="$SNAPSHOT_DIR/release-snapshot.md"

cd "$ROOT"
mkdir -p "$SNAPSHOT_DIR"

instruction_hash="NOT RUN"
if [[ -f instructions/SYSTEM-INSTRUCTIONS.txt ]]; then
  instruction_hash="$(sha256sum instructions/SYSTEM-INSTRUCTIONS.txt | awk '{print $1}')"
fi

zip_status="NOT RUN"
zip_hash="NOT RUN"
zip_size="NOT RUN"
if [[ -f "$RELEASE_ZIP" ]]; then
  zip_status="$RELEASE_ZIP"
  zip_hash="$(sha256sum "$RELEASE_ZIP" | awk '{print $1}')"
  zip_size="$(wc -c < "$RELEASE_ZIP" | tr -d ' ')"
fi

{
  printf '# GPTsAgent Release Snapshot\n\n'
  printf 'Status: NOT VERIFIED until maintainer review and manual Preview are recorded.\n\n'
  printf '## Release ZIP\n\n'
  printf '- Path: `%s`\n' "$zip_status"
  printf '- SHA256: `%s`\n' "$zip_hash"
  printf '- Size bytes: `%s`\n\n' "$zip_size"
  printf '## Builder Instructions\n\n'
  printf '- File: `instructions/SYSTEM-INSTRUCTIONS.txt`\n'
  printf '- SHA256: `%s`\n\n' "$instruction_hash"
  printf '## Knowledge Files\n\n'
  find config -maxdepth 1 -type f -name '*.md' | sort | while read -r file; do
    printf '- `%s` `%s`\n' "$file" "$(sha256sum "$file" | awk '{print $1}')"
  done
  printf '\n## Builder Capability Settings Snapshot\n\n'
  printf '- File uploads: NOT VERIFIED\n'
  printf '- Code Interpreter/Data Analysis: NOT VERIFIED\n'
  printf '- Web search: NOT VERIFIED\n'
  printf '- Apps/connectors: NOT VERIFIED\n'
  printf '- Actions: NOT VERIFIED\n\n'
  printf '## Model Setting\n\n'
  printf '- Selected Builder model: NOT VERIFIED\n\n'
  printf '## Preview Matrix\n\n'
  printf '- Result path: NOT VERIFIED\n'
  printf '- Manual Builder Preview: NOT RUN\n\n'
  printf '## Known Limitations\n\n'
  printf '- This snapshot is local metadata only.\n'
  printf '- It does not require live Builder access.\n'
  printf '- It does not prove live GPT behavior, CI, production, cloud, or user-visible deployment.\n'
} > "$SNAPSHOT"

printf 'Wrote %s\n' "${SNAPSHOT#$ROOT/}"
printf 'Status: PASS\n'
