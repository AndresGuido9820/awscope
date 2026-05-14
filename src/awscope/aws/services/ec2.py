from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from awscope.models import Resource


class Ec2InstancesAdapter:
    service = "ec2"
    resource_type = "instance"

    def __init__(self, client: object, region: str | None) -> None:
        self._client = client
        self._region = region

    def list(self) -> Sequence[Resource]:
        paginator = self._client.get_paginator("describe_instances")  # type: ignore[attr-defined]
        resources: list[Resource] = []
        for page in paginator.paginate():
            for reservation in page.get("Reservations", []):
                for instance in reservation.get("Instances", []):
                    resources.append(self._resource_from_instance(instance))
        return resources

    def _resource_from_instance(self, instance: Mapping[str, Any]) -> Resource:
        instance_id = str(instance.get("InstanceId", "-"))
        tags = {
            str(tag.get("Key")): str(tag.get("Value"))
            for tag in instance.get("Tags", [])
            if tag.get("Key") is not None
        }
        name = tags.get("Name", instance_id)
        state = instance.get("State", {}).get("Name", "unknown")
        instance_type = str(instance.get("InstanceType", "unknown"))
        return Resource(
            service=self.service,
            resource_type=self.resource_type,
            identifier=instance_id,
            name=name,
            region=self._region,
            metadata={"state": str(state), "type": instance_type},
        )
