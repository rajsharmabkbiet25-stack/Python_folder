
import boto3
import logging

from botocore.exceptions import ClientError, BotoCoreError
from config import AWS_REGION


def get_ec2_instances():
    instances = []

    try:
        ec2 = boto3.client("ec2", region_name=AWS_REGION)

        logging.info("Fetching EC2 instances from region: %s", AWS_REGION)

        paginator = ec2.get_paginator("describe_instances")

        for page in paginator.paginate():
            for reservation in page["Reservations"]:
                for instance in reservation["Instances"]:
                    instances.append(instance)

        logging.info(
            "Successfully retrieved %d EC2 instances",
            len(instances)
        )

        return instances

    except ClientError:
        logging.exception("AWS API request failed")
        return None

    except BotoCoreError:
        logging.exception("Boto3 operation failed")
        return None
