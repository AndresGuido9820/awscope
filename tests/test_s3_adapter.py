from fakes import FakeClient

from awscope.aws.services.s3 import S3BucketsAdapter


def test_s3_adapter_lists_buckets() -> None:
    client = FakeClient(responses={"list_buckets": {"Buckets": [{"Name": "my-bucket"}]}})

    resources = S3BucketsAdapter(client).list()

    assert len(resources) == 1
    assert resources[0].service == "s3"
    assert resources[0].name == "my-bucket"
    assert resources[0].region is None
