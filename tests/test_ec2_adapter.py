from fakes import FakeClient

from awscope.aws.services.ec2 import Ec2InstancesAdapter


def test_ec2_adapter_lists_instances() -> None:
    client = FakeClient(
        paginators={
            "describe_instances": [
                {
                    "Reservations": [
                        {
                            "Instances": [
                                {
                                    "InstanceId": "i-123",
                                    "InstanceType": "t3.micro",
                                    "State": {"Name": "running"},
                                    "Tags": [{"Key": "Name", "Value": "api"}],
                                }
                            ]
                        }
                    ]
                }
            ]
        }
    )

    resources = Ec2InstancesAdapter(client, "us-east-1").list()

    assert len(resources) == 1
    assert resources[0].name == "api"
    assert resources[0].identifier == "i-123"
    assert resources[0].metadata == {"state": "running", "type": "t3.micro"}
