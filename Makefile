.PHONY: install test build-docker

CONFIG ?= config/default.toml

install:
	uv sync

test:
	CDE_CONFIG=$(CONFIG) uv run pytest -v

build-docker:
	docker build -f docker/Dockerfile -t cde:latest .
