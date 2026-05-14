from __future__ import annotations

from collections.abc import Sequence

from awscope.models import Resource


class S3BucketsAdapter:
    service = "s3"
    resource_type = "bucket"

    def __init__(self, client: object) -> None:
        self._client = client

    def list(self) -> Sequence[Resource]:
        response = self._client.list_buckets()  # type: ignore[attr-defined]
        resources: list[Resource] = []
        for bucket in response.get("Buckets", []):
            name = str(bucket.get("Name", "-"))
            resources.append(
                Resource(
                    service=self.service,
                    resource_type=self.resource_type,
                    identifier=name,
                    name=name,
                    region=None,
                    metadata={"created": str(bucket.get("CreationDate", ""))},
                )
            )
        return resources
