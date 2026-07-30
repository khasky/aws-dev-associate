# Identity, access & SDK fundamentals

## Core ideas

### IAM users vs roles

- **IAM users** are identities with long-term credentials. **Avoid** embedding access keys in application code or AMIs.
- **IAM roles** are **assumed** by AWS services (Lambda, EC2, ECS tasks) or federated users. They provide **temporary** credentials via **STS**.

Typical setup on the exam: a Lambda **execution role** grants the function permission to call DynamoDB, S3, and so on. No long-lived keys in environment variables.

### Policies

- **Identity-based:** attached to users, groups, roles.
- **Resource-based:** attached to resources (S3 bucket policy, SNS topic policy).

**Least privilege:** grant only the actions and resources required. Use **condition keys** (e.g., `aws:SourceArn`, `kms:ViaService`) when possible.

### STS (`AssumeRole`)

Used for **cross-account** access or **temporary** elevated permissions. Returns `AccessKeyId`, `SecretAccessKey`, `SessionToken`. The session token is **required** for API calls with temporary creds.

---

## AWS CLI & profiles

```ini
# ~/.aws/credentials
[default]
aws_access_key_id = AKIA...
aws_secret_access_key = ...

[project-dev]
role_arn = arn:aws:iam::123456789012:role/Developer
source_profile = default
```

```bash
aws sts get-caller-identity --profile project-dev
```

---

## SDK configuration (boto3 / AWS SDKs)

Resolution order (simplified; see docs for your language):

1. Environment variables (`AWS_ACCESS_KEY_ID`, …)
2. Shared config/credentials files
3. **Container / instance role** (ECS task role, EC2 instance profile)
4. **Lambda execution role** (automatic in Lambda)

**Best practice:** In Lambda, **do not** set access keys; rely on the execution role.

### Retries and timeouts

AWS SDKs implement **automatic retries** with backoff for throttling and transient errors. You can tune **retry mode** (standard / adaptive in newer SDKs) and **timeouts** so your app fails fast instead of hanging.

See [examples/boto3_client_config.py](../examples/boto3_client_config.py).

---

## Cognito (high level for developers)

- **User Pools:** Sign-up/sign-in, JWTs for your API authorizers.
- **Identity Pools (Federated Identities):** Exchange Cognito / social / SAML logins for **AWS credentials** scoped via IAM roles.

Common exam theme: **API Gateway authorizer** validates JWT from a **User Pool**.

---

## Exam-style checkpoints

1. Why should an app on EC2 use an **instance profile** instead of access keys?
2. What does **`sts:AssumeRole`** return, and why is **`SessionToken`** needed?
3. Where would you enforce **least privilege** for a Lambda that only reads one DynamoDB table?

---

## Next

- [Compute & serverless for developers](03-compute-and-serverless.md)
