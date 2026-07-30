# Code examples

Short **snippets** you can copy and adapt for topics that show up on the Developer Associate exam. Meant for learning, not paste-into-prod code.

| File                                                           | Topic                                       |
| -------------------------------------------------------------- | ------------------------------------------- |
| [boto3_client_config.py](boto3_client_config.py)               | Configuring boto3 with retries and timeouts |
| [dynamodb_conditional_write.py](dynamodb_conditional_write.py) | Conditional Put for idempotency             |
| [s3_presign.py](s3_presign.py)                                 | Presigned GET/PUT URLs                      |
| [lambda_handler_minimal.py](lambda_handler_minimal.py)         | API Gateway Lambda proxy response shape     |
| [buildspec.yml](buildspec.yml)                                 | CodeBuild phases                            |
| [template-sam.yaml](template-sam.yaml)                         | Minimal SAM template                        |
| [requirements.txt](requirements.txt)                           | Python dependencies for boto3 examples      |

### Prerequisites

- Python 3.10+
- `pip install -r requirements.txt`
- AWS credentials with least-privilege policies for the operations you test

Set region explicitly in code or via `AWS_REGION` / `AWS_DEFAULT_REGION`.
