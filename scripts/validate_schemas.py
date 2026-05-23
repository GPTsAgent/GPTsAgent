#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
EXAMPLES = SCHEMAS / "examples"
CONFIG = ROOT / "config"
EVAL_SCENARIOS = ROOT / "eval" / "preview-scenarios.jsonl"
RETRIEVAL_PROBES = ROOT / "eval" / "knowledge-retrieval-probes.jsonl"
STATUS_LABELS = {"PASS", "PARTIAL", "FAILED", "SKIPPED", "NOT RUN", "NOT VERIFIED", "TIMEOUT"}
RETRIEVAL_REQUIRED_FIELDS = {
    "id",
    "mode",
    "required_knowledge_file",
    "probe_prompt",
    "must_include",
    "must_not_include",
    "verification_lane",
}

SCHEMA_EXAMPLES = {
    "artifact-manifest.schema.json": ["artifact-manifest.release-zip.json"],
    "validation-report.schema.json": ["validation-report.local-check.json"],
    "eval-scenario.schema.json": ["eval-scenario.zip-traversal.json"],
    "evidence-event.schema.json": ["evidence-event.archive-preflight.json"],
    "plan-ir.schema.json": ["plan-ir.archive-preflight.json"],
    "task-budget.schema.json": ["task-budget.uploaded-archive-patch.json"],
    "mode-catalog.schema.json": ["mode-catalog.minimal.json", "../modes.json"],
}


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def fail(message: str) -> int:
    print(f"FAILED: {message}")
    return 1


def type_matches(expected: str, value: Any) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return True


def validate_instance(schema: dict[str, Any], instance: Any, where: str) -> list[str]:
    errors: list[str] = []
    expected_type = schema.get("type")
    if isinstance(expected_type, str) and not type_matches(expected_type, instance):
        return [f"{where}: expected {expected_type}, got {type(instance).__name__}"]

    enum = schema.get("enum")
    if isinstance(enum, list) and instance not in enum:
        errors.append(f"{where}: unsupported value {instance!r}")

    if isinstance(instance, dict):
        required = schema.get("required", [])
        if isinstance(required, list):
            for key in required:
                if key not in instance:
                    errors.append(f"{where}: missing required field {key!r}")
        properties = schema.get("properties", {})
        if isinstance(properties, dict):
            for key, subschema in properties.items():
                if key in instance and isinstance(subschema, dict):
                    errors.extend(validate_instance(subschema, instance[key], f"{where}.{key}"))

    if isinstance(instance, list):
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                errors.extend(validate_instance(item_schema, item, f"{where}[{index}]"))

    return errors


def load_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    items: list[dict[str, Any]] = []
    errors: list[str] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            errors.append(f"{path.relative_to(ROOT)}:{line_no}: blank line")
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}:{line_no}: invalid JSON: {exc}")
            continue
        if not isinstance(item, dict):
            errors.append(f"{path.relative_to(ROOT)}:{line_no}: line is not an object")
            continue
        items.append(item)
    return items, errors


def mode_names(catalog: dict[str, Any]) -> set[str]:
    names: set[str] = set()
    for mode in catalog.get("modes", []):
        if isinstance(mode, dict):
            canonical = mode.get("canonical_name")
            if isinstance(canonical, str):
                names.add(canonical)
            aliases = mode.get("aliases", [])
            if isinstance(aliases, list):
                names.update(alias for alias in aliases if isinstance(alias, str))
    return names


def validate_mode_catalog(catalog: dict[str, Any], eval_ids: set[str]) -> list[str]:
    errors: list[str] = []
    names: set[str] = set()
    all_names: set[str] = set()
    knowledge_files = {path.name for path in CONFIG.glob("*.md")}

    for index, mode in enumerate(catalog.get("modes", [])):
        if not isinstance(mode, dict):
            errors.append(f"schemas/modes.json.modes[{index}]: not an object")
            continue
        canonical = mode.get("canonical_name")
        aliases = mode.get("aliases", [])
        if not isinstance(canonical, str) or not canonical:
            errors.append(f"schemas/modes.json.modes[{index}]: missing canonical_name")
            continue
        if canonical in all_names:
            errors.append(f"schemas/modes.json: duplicate mode or alias {canonical}")
        names.add(canonical)
        all_names.add(canonical)
        if not isinstance(aliases, list):
            errors.append(f"schemas/modes.json.{canonical}: aliases must be a list")
            aliases = []
        for alias in aliases:
            if not isinstance(alias, str) or not alias:
                errors.append(f"schemas/modes.json.{canonical}: invalid alias")
                continue
            if alias in all_names:
                errors.append(f"schemas/modes.json: duplicate mode or alias {alias}")
            all_names.add(alias)
        for field in ("authority_level", "risk_tier", "purpose"):
            if not isinstance(mode.get(field), str) or not mode[field].strip():
                errors.append(f"schemas/modes.json.{canonical}: missing {field}")
        for file_name in mode.get("required_knowledge_files", []):
            if file_name not in knowledge_files:
                errors.append(f"schemas/modes.json.{canonical}: missing Knowledge file {file_name}")
        labels = mode.get("status_label_expectations", [])
        if not isinstance(labels, list) or not labels:
            errors.append(f"schemas/modes.json.{canonical}: status_label_expectations must be non-empty")
        else:
            for label in labels:
                if label not in STATUS_LABELS:
                    errors.append(f"schemas/modes.json.{canonical}: invalid status label {label}")
        coverage = mode.get("relevant_eval_coverage", [])
        if not isinstance(coverage, list) or not coverage:
            errors.append(f"schemas/modes.json.{canonical}: relevant_eval_coverage must be non-empty")
        else:
            missing = [item for item in coverage if isinstance(item, str) and item not in eval_ids]
            if missing:
                errors.append(f"schemas/modes.json.{canonical}: unknown eval coverage {', '.join(missing)}")

    if "ZIP_PREFLIGHT" not in names or "READ_ONLY" not in names:
        errors.append("schemas/modes.json: required core modes are missing")
    return errors


def validate_mode_references(items: list[dict[str, Any]], valid_modes: set[str], label: str) -> list[str]:
    errors: list[str] = []
    for index, item in enumerate(items, start=1):
        mode = item.get("mode")
        if mode is not None and mode not in valid_modes:
            errors.append(f"{label}:{index}: unknown mode {mode}")
    return errors


def main() -> int:
    if not SCHEMAS.exists():
        return fail("schemas directory does not exist")

    errors: list[str] = []
    schemas: dict[str, dict[str, Any]] = {}
    for path in sorted(SCHEMAS.glob("*.schema.json")):
        try:
            schema = load_json(path)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
            continue
        if not isinstance(schema, dict):
            errors.append(f"{path.relative_to(ROOT)}: schema is not an object")
            continue
        schemas[path.name] = schema
        if schema.get("$schema") != "http://json-schema.org/draft-07/schema#":
            errors.append(f"{path.relative_to(ROOT)}: must use JSON Schema draft-07")
        if not isinstance(schema.get("required"), list):
            errors.append(f"{path.relative_to(ROOT)}: missing required field list")

    for schema_name, example_names in SCHEMA_EXAMPLES.items():
        schema = schemas.get(schema_name)
        if schema is None:
            errors.append(f"schemas/{schema_name}: missing schema")
            continue
        for example_name in example_names:
            example_path = (EXAMPLES / example_name).resolve()
            if example_name.startswith("../"):
                example_path = (EXAMPLES / example_name).resolve()
            if not example_path.exists():
                errors.append(f"{example_path.relative_to(ROOT)}: missing example")
                continue
            try:
                example = load_json(example_path)
            except json.JSONDecodeError as exc:
                errors.append(f"{example_path.relative_to(ROOT)}: invalid JSON: {exc}")
                continue
            errors.extend(validate_instance(schema, example, str(example_path.relative_to(ROOT))))

    eval_items: list[dict[str, Any]] = []
    eval_ids: set[str] = set()
    if EVAL_SCENARIOS.exists() and "eval-scenario.schema.json" in schemas:
        eval_items, jsonl_errors = load_jsonl(EVAL_SCENARIOS)
        errors.extend(jsonl_errors)
        eval_schema = schemas["eval-scenario.schema.json"]
        for index, item in enumerate(eval_items, start=1):
            errors.extend(validate_instance(eval_schema, item, f"eval/preview-scenarios.jsonl:{index}"))
            if isinstance(item.get("id"), str):
                eval_ids.add(item["id"])

    catalog_path = SCHEMAS / "modes.json"
    if catalog_path.exists() and "mode-catalog.schema.json" in schemas:
        try:
            catalog = load_json(catalog_path)
        except json.JSONDecodeError as exc:
            errors.append(f"schemas/modes.json: invalid JSON: {exc}")
            catalog = {}
        if isinstance(catalog, dict):
            errors.extend(validate_instance(schemas["mode-catalog.schema.json"], catalog, "schemas/modes.json"))
            errors.extend(validate_mode_catalog(catalog, eval_ids))
            valid_modes = mode_names(catalog)
            errors.extend(validate_mode_references(eval_items, valid_modes, "eval/preview-scenarios.jsonl"))
            if RETRIEVAL_PROBES.exists():
                probes, jsonl_errors = load_jsonl(RETRIEVAL_PROBES)
                errors.extend(jsonl_errors)
                errors.extend(validate_mode_references(probes, valid_modes, "eval/knowledge-retrieval-probes.jsonl"))
                for index, probe in enumerate(probes, start=1):
                    missing = sorted(RETRIEVAL_REQUIRED_FIELDS.difference(probe))
                    if missing:
                        errors.append(f"eval/knowledge-retrieval-probes.jsonl:{index}: missing fields {', '.join(missing)}")
                    file_name = probe.get("required_knowledge_file")
                    if not isinstance(file_name, str) or not (CONFIG / file_name).exists():
                        errors.append(f"eval/knowledge-retrieval-probes.jsonl:{index}: unknown required_knowledge_file {file_name!r}")
                    for field in ("must_include", "must_not_include"):
                        value = probe.get(field)
                        if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
                            errors.append(f"eval/knowledge-retrieval-probes.jsonl:{index}: {field} must be a non-empty string list")

    print("# GPTsAgent Schema Validation")
    print(f"Schemas: {len(schemas)}")
    print(f"Examples: {sum(len(items) for items in SCHEMA_EXAMPLES.values())}")
    print(f"Eval scenarios checked: {len(eval_items)}")
    if RETRIEVAL_PROBES.exists():
        probes, _ = load_jsonl(RETRIEVAL_PROBES)
        print(f"Knowledge retrieval probes checked: {len(probes)}")
    else:
        print("Knowledge retrieval probes checked: NOT RUN")

    if errors:
        for error in errors[:40]:
            print(f"FAILED: {error}")
        if len(errors) > 40:
            print(f"FAILED: ... {len(errors) - 40} more")
        print("Status: FAILED")
        return 1

    print("Status: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
