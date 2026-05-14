from fakes import FakeClient

from awscope.aws.services.logs import CloudWatchLogsAdapter


def test_logs_adapter_lists_log_groups() -> None:
    client = FakeClient(
        paginators={
            "describe_log_groups": [
                {
                    "logGroups": [
                        {
                            "logGroupName": "/aws/lambda/resize-image",
                            "arn": "arn:aws:logs:us-east-1:123:log-group:/aws/lambda/resize-image",
                            "retentionInDays": 14,
                            "storedBytes": 2048,
                        }
                    ]
                }
            ]
        }
    )

    resources = CloudWatchLogsAdapter(client, "us-east-1").list()

    assert len(resources) == 1
    assert resources[0].name == "/aws/lambda/resize-image"
    assert resources[0].metadata["retention"] == "14"
    assert resources[0].metadata["stored_bytes"] == "2048"
