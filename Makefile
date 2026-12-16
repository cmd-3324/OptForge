.PHONY: help install lint format format-check typecheck test check build clean mypycache

UV ?= uv

help:
	@echo "OptForge targets"
	@echo "  install      Sync the virtual environment (uv sync --all-extras)"
	@echo "  lint         Run ruff"
	@echo "  format       Format with ruff"
	@echo "  format-check Verify formatting without changing files"
	@echo "  typecheck    Run mypy"
	@echo "  test         Run pytest with the coverage gate"
	@echo "  check        lint + format-check + typecheck + test"
	@echo "  build        Build sdist and wheel"
	@echo "  mypycache    Clean Mypy Cache Folder(Forever)."
	@echo "  clean        Remove caches and build artifacts"

install:
	$(UV) sync --all-extras

lint:
	$(UV) run ruff check .

mypycache:
	@remove-item -recurse -force .mypy_cache/
	
format:
	$(UV) run ruff format .

format-check:
	$(UV) run ruff format --check .

typecheck:
	$(UV) run mypy src

test:
	$(UV) run pytest --cov=optforge --cov-report=term-missing

check: lint format-check typecheck test

build:
	$(UV) build

clean:
	$(UV) run python -c "import pathlib, shutil; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]; [shutil.rmtree(pathlib.Path(p), ignore_errors=True) for p in ('.mypy_cache', '.ruff_cache', '.pytest_cache', 'dist', 'build', 'htmlcov')]; [pathlib.Path(p).unlink(missing_ok=True) for p in ('.coverage',)]"
