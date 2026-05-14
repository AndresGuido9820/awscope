from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class AwsContext:
    profile: str | None
    region: str | None

    @property
    def label(self) -> str:
        profile = self.profile or "default"
        region = self.region or "global/default-region"
        return f"{profile} @ {region}"


@dataclass(frozen=True)
class Resource:
    service: str
    resource_type: str
    identifier: str
    name: str
    region: str | None
    metadata: Mapping[str, str]

    def as_row(self) -> list[str]:
        return [
            self.service,
            self.resource_type,
            self.name,
            self.identifier,
            self.region or "-",
        ]
