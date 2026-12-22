# Changelog

## 0.2.0

- Add `papilio_cli.commands.Commands` and the optional `dishka` extra for
  async commands on Typer groups. Services come from the project's scope.
- Register exception formatters per project or group. Diagnostics use stderr
  and exit code 1 after the command scope closes.

## 0.1.0

- Set up the typed package, bilingual README, and installed-wheel checks.
- Add a Rich project banner with FIGlet lettering and caller-supplied startup
  details.
- Add separate terminal channels, Rich logging handlers, table and JSON
  output, progress, status, prompts, and an optional Rich Click theme.
