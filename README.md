# TP4 - Python package (Poetry, Tests, Docs, CI)

Project built by following the "Build Python Package" tutorial.

## Links

- GitHub repo: `https://github.com/mahdiznaidi/Package-creation`
- PyPI package: `https://pypi.org/project/package-creation-mahdiznaidi/`

## Goal

Build a complete Python package with:

- `src/` layout
- unit tests (`pytest`, `pytest-cov`)
- lint/format (`ruff`) + `pre-commit` hooks
- Sphinx documentation
- GitHub Actions workflows (tests + docs deployment)
- PyPI publishing

## Project tree

```text
.
|-- .github/workflows/
|   |-- sphinx_doc.yaml
|   `-- tests.yaml
|-- docs/
|   |-- _static/
|   |-- _templates/
|   |-- Makefile
|   |-- conf.py
|   |-- index.rst
|   |-- make.bat
|   `-- modules.rst
|-- src/package_creation_tutorial/
|   |-- __init__.py
|   |-- main.py
|   `-- string_ops.py
|-- tests/
|   `-- test_string_ops.py
|-- .gitignore
|-- .pre-commit-config.yaml
|-- main.py
|-- pyproject.toml
`-- README.md
```

## Prerequisites

- Python 3.11+ (3.12 recommended)
- Poetry
- Git

Install Poetry (example with `pipx`):

```bash
pipx install poetry
```

## Install and run

```bash
poetry install --with dev
poetry build
poetry run python main.py
```

## Tests and coverage

```bash
poetry run pytest
poetry run pytest --cov src/
```

## Ruff and pre-commit

```bash
poetry run ruff check --fix .
poetry run pre-commit install
poetry run pre-commit run --all-files
```

## Sphinx docs

```bash
cd docs
make html
```

Windows alternative:

```powershell
cd docs
.\make.bat html
```

Generated docs entrypoint:

- `docs/build/html/index.html`

## GitHub Actions

- `.github/workflows/tests.yaml`: run tests on push/PR
- `.github/workflows/sphinx_doc.yaml`: build docs + publish to `gh-pages`

Required GitHub settings:

1. `Settings > Actions > General`
2. Enable `Read and write permissions` for `GITHUB_TOKEN`
3. `Settings > Pages` -> set branch to `gh-pages`

## Publish to PyPI

```bash
poetry config pypi-token.pypi <YOUR_TOKEN>
poetry build
poetry publish
```

## Useful commands

```bash
poetry run python -m package_creation_tutorial.main
poetry run pytest -q
poetry run ruff check .
```

## Author

Mehdi Znaidi (M2 DataViz, TP4)
