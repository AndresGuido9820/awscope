from __future__ import annotations

from collections.abc import Sequence

from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError, ProfileNotFound
from textual import on
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import DataTable, Footer, Header, ListItem, ListView, Static

from awscope.aws.session import AwsSessionFactory
from awscope.models import Resource
from awscope.registry import SUPPORTED_SERVICES, build_adapter


class AwscopeApp(App[None]):
    CSS = """
    Screen {
        layout: vertical;
    }

    #context {
        padding: 0 1;
        height: 3;
        background: $panel;
    }

    #body {
        height: 1fr;
    }

    #services {
        width: 24;
        border: solid $accent;
    }

    #resources {
        width: 1fr;
        border: solid $accent;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "refresh", "Refresh"),
    ]

    def __init__(self, profile: str | None = None, region: str | None = None) -> None:
        super().__init__()
        self.session = AwsSessionFactory(profile=profile, region=region)
        self.selected_service = SUPPORTED_SERVICES[0]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(f"Read-only AWS context: {self.session.context.label}", id="context")
        with Horizontal(id="body"):
            yield ListView(
                *[ListItem(Static(service), name=service) for service in SUPPORTED_SERVICES],
                id="services",
            )
            yield DataTable(id="resources")
        yield Footer()

    def on_mount(self) -> None:
        table = self.query_one("#resources", DataTable)
        table.add_columns("Service", "Type", "Name", "Identifier", "Region")
        self.refresh_resources()

    @on(ListView.Selected, "#services")
    def service_selected(self, event: ListView.Selected) -> None:
        if event.item.name is None:
            return
        self.selected_service = event.item.name
        self.refresh_resources()

    def action_refresh(self) -> None:
        self.refresh_resources()

    def refresh_resources(self) -> None:
        table = self.query_one("#resources", DataTable)
        table.clear()
        try:
            resources = build_adapter(self.selected_service, self.session).list()
        except (
            BotoCoreError,
            ClientError,
            NoCredentialsError,
            ProfileNotFound,
            ValueError,
        ) as error:
            self.notify(str(error), severity="error")
            resources = []
        self._render_resources(resources)

    def _render_resources(self, resources: Sequence[Resource]) -> None:
        table = self.query_one("#resources", DataTable)
        for resource in resources:
            table.add_row(*resource.as_row())
