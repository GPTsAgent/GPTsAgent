.PHONY: prework prework-local open-prs open-prs-soft validate check check-local check-online prepublish-audit prepublish-audit-local extract-instructions release-zip release-artifacts eval-fixtures schemas archive-fixtures labels-dry-run clean

prework:
	git status --short --branch
	python3 scripts/check_open_prs.py

prework-local:
	git status --short --branch

open-prs:
	python3 scripts/check_open_prs.py

open-prs-soft:
	python3 scripts/check_open_prs.py --soft

validate:
	python3 scripts/validate_workspace.py

check-local:
	python3 scripts/extract_instructions.py
	python3 scripts/compile_prompt.py --check --compare-current
	python3 scripts/validate_workspace.py
	python3 scripts/validate_eval_fixtures.py
	python3 -m py_compile scripts/*.py
	python3 scripts/validate_schemas.py
	python3 scripts/generate_archive_fixtures.py
	python3 scripts/validate_archive_fixtures.py
	python3 scripts/build_release_zip.py
	python3 scripts/validate_release_artifacts.py

check:
	$(MAKE) check-local

check-online:
	python3 scripts/check_open_prs.py --soft --allow-dependency-workflow-overlap
	python3 scripts/sync_labels.py --dry-run --soft

prepublish-audit:
	python3 scripts/prepublish_audit.py

prepublish-audit-local:
	python3 scripts/prepublish_audit.py --local

eval-fixtures:
	python3 scripts/validate_eval_fixtures.py

schemas:
	python3 scripts/validate_schemas.py

archive-fixtures:
	python3 scripts/generate_archive_fixtures.py
	python3 scripts/validate_archive_fixtures.py

extract-instructions:
	python3 scripts/extract_instructions.py

release-zip:
	python3 scripts/build_release_zip.py

release-artifacts:
	python3 scripts/build_release_zip.py
	python3 scripts/validate_release_artifacts.py

labels-dry-run:
	python3 scripts/sync_labels.py --dry-run --soft

clean:
	rm -rf dist .release _release _evidence
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +
