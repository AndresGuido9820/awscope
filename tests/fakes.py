from __future__ import annotations

from collections.abc import Iterable
from typing import Any


class FakePaginator:
    def __init__(self, pages: Iterable[dict[str, Any]]) -> None:
        self._pages = list(pages)

    def paginate(self) -> list[dict[str, Any]]:
        return self._pages


class FakeClient:
    def __init__(
        self,
        paginators: dict[str, Iterable[dict[str, Any]]] | None = None,
        responses: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        self._paginators = paginators or {}
        self._responses = responses or {}

    def get_paginator(self, operation_name: str) -> FakePaginator:
        return FakePaginator(self._paginators[operation_name])

    def list_buckets(self) -> dict[str, Any]:
        return self._responses["list_buckets"]
