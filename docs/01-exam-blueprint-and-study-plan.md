# Exam blueprint & study plan

## Exam at a glance

| Attribute          | Typical details (verify on AWS)                                                                                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Exam code**      | DVA-C02                                                                                                                                                                         |
| **Format**         | Multiple choice and multiple response                                                                                                                                           |
| **Delivery**       | Pearson VUE testing center or online proctored                                                                                                                                  |
| **Official guide** | [AWS Certified Developer – Associate Exam Guide (PDF)](https://d1.awsstatic.com/training-and-certification/docs-dev-associate/AWS-Certified-Developer-Associate_Exam-Guide.pdf) |

Percentages and service lists **change**; the PDF is the source of truth.

---

## What “Developer Associate” really tests

**Solutions Architect – Associate** is heavier on architecture diagrams. Developer Associate leans on **implementation**: SDK calls, pipelines, debugging, and how services connect in code, not only which box belongs where.

You should be able to:

1. **Explain trade-offs** (e.g., SQS vs SNS vs EventBridge for an event).
2. **Choose integration patterns** (sync HTTP vs async queue vs orchestrated workflows).
3. **Apply security defaults** (IAM roles, encryption, least privilege, no secrets in code).
4. **Read and reason about** CloudFormation/SAM/CDK-style templates at a basic level.
5. **Troubleshoot** using logs, metrics, and traces.

---

## Domain-aligned study plan (8 weeks example)

Assume **6–10 hours/week** of focused study. Adjust to your background.

| Week | Focus                           | Outcomes                                                                           |
| ---- | ------------------------------- | ---------------------------------------------------------------------------------- |
| 1    | IAM, accounts, STS, SDK config  | You can explain roles vs users, `AssumeRole`, and why Lambdas use execution roles. |
| 2    | Lambda, API Gateway, SAM basics | Deploy one HTTP API backed by Lambda; use env vars and IAM policies.               |
| 3    | DynamoDB                        | Partition/sort keys, GSIs, strong vs eventual consistency, streams (conceptually). |
| 4    | S3                              | Bucket policies, presigned URLs, storage classes, lifecycle (when to use which).   |
| 5    | SQS, SNS, EventBridge           | Build fan-out or queue-based worker; understand ordering and duplicates.           |
| 6    | CI/CD                           | CodePipeline + CodeBuild; deployment strategies (Canary/Linear where applicable).  |
| 7    | Security                        | KMS envelopes, Secrets Manager vs SSM Parameter Store, Cognito at a high level.    |
| 8    | Observability & review          | CloudWatch Logs Insights, X-Ray segments, full practice exams                      |

---

## Study tactics that work

1. **Hands-on first:** Every abstract concept (e.g., “visibility timeout”) should map to something you configured or broke on purpose.
2. **Teach it:** For each service, write a one-paragraph “when I use this vs that.”
3. **Read error messages:** Practice fixing `AccessDenied`, `Throttling`, and Lambda timeouts. Exam questions love those failure modes.
4. **Track changes:** Note the exam guide revision date; if AWS announces blueprint updates, re-check domains.

---

## Related guides

- [Identity, access & SDK fundamentals](02-identity-access-and-sdk.md)
- [Compute & serverless for developers](03-compute-and-serverless.md)
