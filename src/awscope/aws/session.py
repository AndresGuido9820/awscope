from __future__ import annotations

from collections.abc import Sequence
from typing import cast

import boto3
from botocore.session import Session as BotocoreSession

from awscope.models import AwsContext


class AwsSessionFactory:
    def __init__(self, profile: str | None = None, region: str | None = None) -> None:
        self.context = AwsContext(profile=profile, region=region)
        self._session = boto3.Session(profile_name=profile, region_name=region)

    def client(self, service_name: str) -> object:
        return self._session.client(service_name)


def list_profiles() -> Sequence[str]:
    return cast("Sequence[str]", BotocoreSession().available_profiles)
