# Release Snapshot Template

Purpose: Define the local release snapshot metadata captured before maintainer review or rollback planning.

Use this file when: preparing a release candidate, comparing release ZIPs, or recording rollback inputs.

Related files: `scripts/snapshot_release.sh`, `dist/RELEASE-MANIFEST.json`, `docs/PREVIEW-TEST-MATRIX.md`, `.gitignore`

## Scope

The snapshot is local metadata only. It does not require live GPT Builder access and does not prove live GPT behavior. Builder settings, selected model, and Preview results remain placeholders unless a maintainer supplies or records them.

Run:

```bash
bash scripts/snapshot_release.sh
```

The script writes `_release/release-snapshot.md`. `_release/` is ignored by Git and excluded from release ZIPs.

## Captured Fields

- release ZIP path;
- release ZIP SHA256 checksum;
- Builder instruction text SHA256;
- Knowledge file list with SHA256 hashes;
- Builder capability settings snapshot placeholders;
- selected model placeholder;
- Preview matrix result path placeholder;
- known limitations.

## Rollback Use

Use the snapshot to identify the previous release ZIP, instruction hash, and Knowledge file hashes before republishing an older reviewed package. Do not treat a snapshot as live Builder evidence.

## Operational Rule

Snapshot local release metadata, then keep Builder upload, Preview, and publication as separate maintainer-controlled evidence lanes.
