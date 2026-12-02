PYTHON ?= python
.DEFAULT_GOAL := check-sync

PACKAGES := skills/semantic-knowledge-graph-codex \
            skills/semantic-knowledge-graph-claude-code \
            skills/semantic-knowledge-graph-opencode
SHARED_FILES := requirements.txt \
                scripts/graph_io.py scripts/validate_graph.py scripts/export_graph.py \
                assets/viewer.html \
                references/visualization-template.md references/visualization-tools.md

.PHONY: sync check-sync

sync:
	@set -eu; \
	for package in $(PACKAGES); do \
		for file in $(SHARED_FILES); do \
			mkdir -p "$$package/$$(dirname "$$file")"; \
			cp "shared/$$file" "$$package/$$file"; \
		done; \
		cp LICENSE "$$package/LICENSE"; \
	done

check-sync:
	$(PYTHON) -m unittest discover -s tests -p test_packages.py -v
