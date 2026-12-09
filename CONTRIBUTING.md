# Contributing to Papilio CLI

Use Python 3.11 through 3.14 and pip 25.1 or later.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade 'pip>=25.1'
python -m pip install --group dev -e .
python -m ruff check .
python -m ruff format --check .
python -m pyright --pythonpath "$(command -v python)"
python -m pytest
python -m build
python -m twine check --strict dist/*
```

Preview a project banner with `papilio-cli papilio-tasks`. Render the README in light
and dark modes when changing its artwork. Check a narrow terminal and
`NO_COLOR=1 papilio-cli` when changing terminal styling.

## Release

Verify the release commit on GitHub Actions. Make a matching `v<version>`
tag, then run CI on it with `publish=true`. The workflow checks the version
and changelog, publishes the tested artifacts using the PyPI Trusted
Publisher for `ci.yml` and environment `pypi`, verifies an installation from
PyPI, and attaches the same artifacts to the GitHub release.
