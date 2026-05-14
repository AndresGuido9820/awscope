import pytest

from awscope.aws.services import Ec2InstancesAdapter, S3BucketsAdapter
from awscope.models import AwsContext
from awscope.registry import build_adapter


class FakeSession:
    context = AwsContext(profile="dev", region="us-east-1")

    def client(self, service_name: str) -> object:
        return object()


def test_build_adapter_returns_service_adapter() -> None:
    assert isinstance(build_adapter("ec2", FakeSession()), Ec2InstancesAdapter)  # type: ignore[arg-type]
    assert isinstance(build_adapter("s3", FakeSession()), S3BucketsAdapter)  # type: ignore[arg-type]


def test_build_adapter_rejects_unknown_service() -> None:
    with pytest.raises(ValueError, match="Unsupported service"):
        build_adapter("iam", FakeSession())  # type: ignore[arg-type]
