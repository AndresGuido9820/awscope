from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from awscope.models import Resource


class CloudWatchLogsAdapter:
    service = "logs"
    resource_type = "log-group"

    def __init__(self, client: object, region: str | None) -> None:
        self._client = client
        self._region = region

    def list(self) -> Sequence[Resource]:
        paginator = self._client.get_paginator("describe_log_groups")  # type: ignore[attr-defined]
        return [
            self._resource_from_log_group(log_group)
            for page in paginator.paginate()
            for log_group in page.get("logGroups", [])
        ]

    def _resource_from_log_group(self, log_group: Mapping[str, Any]) -> Resource:
        name = str(log_group.get("logGroupName", "-"))
        return Resource(
            service=self.service,
            resource_type=self.resource_type,
            identifier=str(log_group.get("arn", name)),
            name=name,
            region=self._region,
            metadata={
                "retention": str(log_group.get("retentionInDays", "never")),
                "stored_bytes": str(log_group.get("storedBytes", 0)),
            },
        )
