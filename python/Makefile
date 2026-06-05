.PHONY: sync clean

sync:
	uv sync

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf dist/ build/ cdktf.out/ .venv/ .mypy_cache/ .ruff_cache/
