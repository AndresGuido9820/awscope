from __future__ import annotations

from awscope.aws.services import (
    CloudWatchLogsAdapter,
    Ec2InstancesAdapter,
    LambdaFunctionsAdapter,
    ResourceAdapter,
    S3BucketsAdapter,
)
from awscope.aws.session import AwsSessionFactory

SUPPORTED_SERVICES = ("ec2", "s3", "lambda", "logs")


def build_adapter(service: str, session: AwsSessionFactory) -> ResourceAdapter:
    normalized = service.lower()
    if normalized == "ec2":
        return Ec2InstancesAdapter(session.client("ec2"), session.context.region)
    if normalized == "s3":
        return S3BucketsAdapter(session.client("s3"))
    if normalized == "lambda":
        return LambdaFunctionsAdapter(session.client("lambda"), session.context.region)
    if normalized == "logs":
        return CloudWatchLogsAdapter(session.client("logs"), session.context.region)
    message = f"Unsupported service: {service}. Supported services: {', '.join(SUPPORTED_SERVICES)}"
    raise ValueError(message)
