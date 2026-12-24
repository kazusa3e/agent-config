.DEFAULT_GOAL := help
.PHONY: help check apply diff

help:
	@printf '%s\n' \
		'make apply [HOST=name]  Generate and link skills and instructions' \
		'make diff [HOST=name]   Compare current out/ with the selected host output' \
		'make check              Validate configs and resource references' \
		'' \
		'Default host: local short hostname (override with HOST=name)'

check:
	@bin/agentsctl check

apply:
	@bin/agentsctl apply -- "$(HOST)"

diff:
	@bin/agentsctl diff -- "$(HOST)"
