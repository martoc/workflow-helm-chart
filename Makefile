.PHONY: init validate

# Called by the tagging workflow (martoc/workflow-github-actions publish.yml) before a version
# is tagged, so a commit that fails these gets no tag.

init:
	python3 -c 'import yaml' || python3 -m pip install pyyaml==6.0.3

validate:
	python3 tests/validate-workflows.py
