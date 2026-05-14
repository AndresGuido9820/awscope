from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from awscope.models import Resource


class LambdaFunctionsAdapter:
    service = "lambda"
    resource_type = "function"

    def __init__(self, client: object, region: str | None) -> None:
        self._client = client
        self._region = region

    def list(self) -> Sequence[Resource]:
        paginator = self._client.get_paginator("list_functions")  # type: ignore[attr-defined]
        return [
            self._resource_from_function(function)
            for page in paginator.paginate()
            for function in page.get("Functions", [])
        ]

    def _resource_from_function(self, function: Mapping[str, Any]) -> Resource:
        name = str(function.get("FunctionName", "-"))
        return Resource(
            service=self.service,
            resource_type=self.resource_type,
            identifier=str(function.get("FunctionArn", name)),
            name=name,
            region=self._region,
            metadata={
                "runtime": str(function.get("Runtime", "unknown")),
                "modified": str(function.get("LastModified", "")),
            },
        )
