"""Tiny CLI used by the app fixture so the repo reads like a real app."""

import click
import requests


def user_agent() -> str:
    """Return the default requests user-agent (no network call)."""
    return requests.utils.default_user_agent()


def greet() -> str:
    return "hello from the app fixture"


@click.command()
def cli() -> None:
    """Print a greeting."""
    click.echo(greet())


if __name__ == "__main__":
    cli()
