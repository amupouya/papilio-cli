from argparse import ArgumentParser, Namespace
from importlib.metadata import version

from .banner import show_banner


class _Options(Namespace):
    title: str
    subtitle: str | None
    detail: list[str] | None


def main() -> None:
    """Preview a Papilio project banner."""
    release = version("papilio-cli")
    parser = ArgumentParser(
        prog="papilio-cli",
        description="Preview the Papilio terminal banner.",
    )
    parser.add_argument("title", nargs="?", default="papilio-cli")
    parser.add_argument("--subtitle", help="Describe the service that is starting.")
    parser.add_argument(
        "--detail", action="append", metavar="LABEL=VALUE", help="Add a startup detail."
    )
    parser.add_argument("-V", "--version", action="version", version=release)
    options = _Options()
    parser.parse_args(namespace=options)
    details: dict[str, str] = {}
    for item in options.detail or ():
        key, sep, value = item.partition("=")
        if not key or not sep:
            parser.error("--detail requires LABEL=VALUE")
        details[key] = value
    show_banner(options.title, subtitle=options.subtitle, details=details)
