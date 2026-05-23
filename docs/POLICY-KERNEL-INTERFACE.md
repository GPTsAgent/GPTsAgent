# Policy Kernel Interface

Purpose: Sketch a future static policy contract for enforcing GPTsAgent safety decisions without building a backend in this repository.

Use this file when: discussing future enforcement interfaces, typed policy checks, or schema-driven refusal and archive gates.

Related files: `schemas/modes.json`, `schemas/task-budget.schema.json`, `schemas/evidence-event.schema.json`, `config/SAFETY-REFUSAL-POLICY.md`, `config/ZIP-SAFETY-POLICY.md`

## Status

Future-facing specification: `NOT IMPLEMENTED`.

This repository does not include a live policy service, production operator, remote executor, Actions backend, MCP bridge, or hidden autonomous process.

## Static Contract Inputs

A future policy kernel could accept:

- selected mode from `schemas/modes.json`;
- task budget from `schemas/task-budget.schema.json`;
- archive preflight findings;
- secret hygiene findings;
- requested operation;
- evidence lane status.

## Static Contract Outputs

A future policy kernel could return:

- allow;
- narrow;
- refuse;
- require manual confirmation;
- require more evidence;
- status label and evidence text.

## Operational Rule

Keep policy enforcement contracts explicit and testable. Do not imply this static Custom GPT package currently runs a deployed policy service.
