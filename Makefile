.PHONY: setup test lint format check

setup:   ## Instala Python y dependencias
	uv sync

test:    ## Corre las pruebas
	uv run pytest

lint:    ## Revisa estilo y errores comunes
	uv run ruff check .
	uv run ruff format --check .

format:  ## Corrige el formato automáticamente
	uv run ruff check --fix .
	uv run ruff format .

check: lint test  ## Lo mismo que corre GitHub Actions
