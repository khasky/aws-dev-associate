"""
boto3 client with explicit retries and timeouts.

Useful for: understanding SDK resilience vs application-level idempotency.
Docs: https://boto3.amazonaws.com/v1/documentation/api/latest/guide/retries.html
"""

import boto3
from botocore.config import Config

# "standard" mode: retry throttling and transient errors with exponential backoff.
# max_attempts includes the initial request in botocore's counting semantics.
config = Config(
    region_name="us-east-1",
    retries={"max_attempts": 5, "mode": "standard"},
    connect_timeout=3,
    read_timeout=10,
)

# Example: DynamoDB client reuses this config for all calls made with it.
dynamodb = boto3.client("dynamodb", config=config)


def list_tables_page_by_page():
    """Demonstrate pagination — never assume one response has all items."""
    paginator = dynamodb.get_paginator("list_tables")
    for page in paginator.paginate():
        for name in page.get("TableNames", []):
            yield name


if __name__ == "__main__":
    for table in list_tables_page_by_page():
        print(table)
