from awscope.models import AwsContext, Resource


def test_context_label_uses_defaults_when_missing() -> None:
    context = AwsContext(profile=None, region=None)

    assert context.label == "default @ global/default-region"


def test_resource_as_row_has_display_fields() -> None:
    resource = Resource(
        service="ec2",
        resource_type="instance",
        identifier="i-123",
        name="api",
        region="us-east-1",
        metadata={"state": "running"},
    )

    assert resource.as_row() == ["ec2", "instance", "api", "i-123", "us-east-1"]
