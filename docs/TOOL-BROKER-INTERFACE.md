# Tool Broker Interface

Purpose: Sketch a future static tool-routing contract for GPTsAgent without adding a live backend or remote execution broker.

Use this file when: discussing future tool mediation, capability routing, or Actions design boundaries.

Related files: `config/CAPABILITIES-MAP.md`, `docs/POLICY-KERNEL-INTERFACE.md`, `schemas/artifact-manifest.schema.json`, `schemas/plan-ir.schema.json`

## Status

Future-facing specification: `NOT IMPLEMENTED`.

GPTsAgent currently remains a static Custom GPT package for uploaded-file and sandbox artifact workflows. It is not a cloud daemon, CI runner, local filesystem agent, remote shell, MCP service, or production tool broker.

## Static Route Shape

A future broker contract could describe:

- requested operation;
- selected mode;
- required capability;
- input references;
- output references;
- confirmation requirement;
- evidence event to emit.

## Forbidden Routes

The current and future design must reject:

- raw shell Actions;
- unrestricted filesystem APIs;
- credential exfiltration;
- unknown archive code execution;
- hidden background continuation;
- production mutation without explicit scoped backend, authentication, audit logs, rate limits, privacy policy, and confirmation.

## Operational Rule

Use this as a design boundary only. Do not present it as current deployed capability.
