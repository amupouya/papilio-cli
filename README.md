<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" width="540" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
  <p>Rich terminal output, logging, and CLI presentation for modular Python applications.</p>
  <p>Built on <a href="https://rich.readthedocs.io/">Rich</a>.</p>
  <p>
    <a href="CHANGELOG.md"><img alt="Repository version 0.2.0" src="https://img.shields.io/badge/version-0.2.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-cli/"><img alt="Published version on PyPI" src="https://img.shields.io/pypi/v/papilio-cli?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-cli/"><img alt="Python 3.11–3.14" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="docs/README.md">Documentation</a> ·
    <a href="https://github.com/amupouya/papilio-cli/releases">Releases</a> ·
    <a href="CHANGELOG.md">Changelog</a> ·
    <a href="CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/amupouya/papilio-cli/actions/workflows/ci.yml">CI</a> ·
    <a href="README.fa.md">فارسی</a>
  </p>
</div>

Papilio CLI provides project banners, paired output and diagnostic consoles,
Rich logging handlers, tables, JSON output, progress, and interactive prompts.
Use the optional Click extra for branded help without replacing your existing
command or log configuration. [See the toolkit guide](docs/README.md).

Use `papilio-cli[dishka]` for [async Typer commands](docs/README.md#async-commands)
with injected services and scoped error handling.

## Try the banner

Install the package and preview a startup banner.

```bash
python -m pip install papilio-cli
papilio-cli papilio-tasks --subtitle "Starting the Taskiq worker" \
  --detail "Entry point=app.tasks:broker"
```

The preview writes to stderr in a terminal and leaves redirected output
alone. `papilio-cli --version` prints only the version to stdout.

```python
from papilio_cli import show_banner

show_banner("papilio-tasks", subtitle="Starting the Taskiq worker")
```

[Papilio Tasks](https://github.com/amupouya/papilio-tasks) and
[Papilio API](https://github.com/amupouya/papilio-api) use the toolkit in their
own CLI entry points. The preview does not install or invoke either project.

## License

[MIT](LICENSE)
