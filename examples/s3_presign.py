"""
Generate presigned URLs for S3 — clients upload/download without AWS credentials.

Requires IAM permission on the signer: s3:PutObject / s3:GetObject as appropriate.
"""

import boto3

s3 = boto3.client("s3", region_name="us-east-1")


def presigned_put_url(bucket: str, key: str, expires_in: int = 300) -> str:
    return s3.generate_presigned_url(
        ClientMethod="put_object",
        Params={"Bucket": bucket, "Key": key},
        ExpiresIn=expires_in,
    )


def presigned_get_url(bucket: str, key: str, expires_in: int = 300) -> str:
    return s3.generate_presigned_url(
        ClientMethod="get_object",
        Params={"Bucket": bucket, "Key": key},
        ExpiresIn=expires_in,
    )
