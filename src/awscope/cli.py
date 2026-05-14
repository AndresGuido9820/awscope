from __future__ import annotations

from typing import Annotated

import typer
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError, ProfileNotFound
from rich.console import Console
from rich.table import Table

from awscope.aws.session import AwsSessionFactory, list_profiles
from awscope.registry import SUPPORTED_SERVICES, build_adapter
from awscope.tui.app import AwscopeApp

app = typer.Typer(
    name="awscope",
    help="A safe, keyboard-driven AWS inspector for the terminal.",
    no_args_is_help=True,
)
console = Console()


ProfileOption = Annotated[str | None, typer.Option("--profile", "-p", help="AWS profile name.")]
RegionOption = Annotated[str | None, typer.Option("--region", "-r", help="AWS region.")]


@app.command("profiles")
def profiles() -> None:
    """List AWS profiles discovered from local AWS config."""
    discovered_profiles = list_profiles()
    if not discovered_profiles:
        console.print("[yellow]No named AWS profiles found.[/yellow]")
        raise typer.Exit(0)
    for profile in discovered_profiles:
        console.print(profile)


@app.command("services")
def services() -> None:
    """List services supported by awscope."""
    for service in SUPPORTED_SERVICES:
        console.print(service)


@app.command("list")
def list_resources(
    service: Annotated[str, typer.Argument(help="Service to inspect: ec2, s3, lambda, logs.")],
    profile: ProfileOption = None,
    region: RegionOption = None,
) -> None:
    """List resources for a supported AWS service."""
    try:
        session = AwsSessionFactory(profile=profile, region=region)
        resources = build_adapter(service, session).list()
    except ValueError as error:
        console.print(f"[red]{error}[/red]")
        raise typer.Exit(2) from error
    except (BotoCoreError, ClientError, NoCredentialsError, ProfileNotFound) as error:
        console.print(f"[red]AWS error:[/red] {error}")
        raise typer.Exit(1) from error

    table = Table(title=f"{service} resources")
    table.add_column("Service")
    table.add_column("Type")
    table.add_column("Name")
    table.add_column("Identifier")
    table.add_column("Region")
    for resource in resources:
        table.add_row(*resource.as_row())
    console.print(table)


@app.command("tui")
def tui(profile: ProfileOption = None, region: RegionOption = None) -> None:
    """Open the interactive terminal UI."""
    AwscopeApp(profile=profile, region=region).run()
