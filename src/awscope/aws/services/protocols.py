from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from awscope.models import Resource


class ResourceAdapter(Protocol):
    service: str
    resource_type: str

    def list(self) -> Sequence[Resource]:
        """Return resources for this adapter."""
