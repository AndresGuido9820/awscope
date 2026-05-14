from fakes import FakeClient

from awscope.aws.services.lambda_functions import LambdaFunctionsAdapter


def test_lambda_adapter_lists_functions() -> None:
    client = FakeClient(
        paginators={
            "list_functions": [
                {
                    "Functions": [
                        {
                            "FunctionName": "resize-image",
                            "FunctionArn": "arn:aws:lambda:us-east-1:123:function:resize-image",
                            "Runtime": "python3.12",
                            "LastModified": "2026-05-14T00:00:00.000+0000",
                        }
                    ]
                }
            ]
        }
    )

    resources = LambdaFunctionsAdapter(client, "us-east-1").list()

    assert len(resources) == 1
    assert resources[0].name == "resize-image"
    assert resources[0].metadata["runtime"] == "python3.12"
