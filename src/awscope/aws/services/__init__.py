from awscope.aws.services.ec2 import Ec2InstancesAdapter
from awscope.aws.services.lambda_functions import LambdaFunctionsAdapter
from awscope.aws.services.logs import CloudWatchLogsAdapter
from awscope.aws.services.protocols import ResourceAdapter
from awscope.aws.services.s3 import S3BucketsAdapter

__all__ = [
    "CloudWatchLogsAdapter",
    "Ec2InstancesAdapter",
    "LambdaFunctionsAdapter",
    "ResourceAdapter",
    "S3BucketsAdapter",
]
