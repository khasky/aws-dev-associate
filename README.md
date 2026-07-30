# Everything you need to know to become AWS Developer Associate

This repo is a **structured study guide** for the [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/) exam (**DVA-C02**). The angle is practical: IAM and credentials, serverless and containers, data stores, messaging, APIs, CI/CD, and observability. That list tracks what you actually wire up in real projects.

> **Disclaimer:** AWS updates services and exam content over time. Always confirm the [official exam guide](https://d1.awsstatic.com/training-and-certification/docs-dev-associate/AWS-Certified-Developer-Associate_Exam-Guide.pdf) (PDF) and [AWS documentation](https://docs.aws.amazon.com/) before the exam.

---

## How to use this repo

| Step | Action                                                                                                                           |
| ---- | -------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Read [Exam blueprint & study plan](docs/01-exam-blueprint-and-study-plan.md) for domains, timing, and a realistic prep schedule. |
| 2    | Work through the **docs** in order, or jump to weak areas.                                                                       |
| 3    | Run and adapt the **code examples** in [`examples/`](examples/README.md). Hands-on beats skimming.                               |
| 4    | Drill **exam-style reasoning**: choose the _best_ AWS-managed solution for constraints (cost, ops, security, latency).           |

---

## Documentation map

| Topic                                             | Guide                                                                                             |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Exam structure, domains, study tactics            | [01 – Exam blueprint & study plan](docs/01-exam-blueprint-and-study-plan.md)                      |
| IAM, credentials, SDK configuration               | [02 – Identity, access & SDK fundamentals](docs/02-identity-access-and-sdk.md)                    |
| Lambda, API Gateway, containers on AWS            | [03 – Compute & serverless for developers](docs/03-compute-and-serverless.md)                     |
| S3, DynamoDB, caching, file workflows             | [04 – Storage & application data](docs/04-storage-and-application-data.md)                        |
| SQS, SNS, EventBridge, Step Functions             | [05 – Integration, messaging & orchestration](docs/05-integration-messaging-orchestration.md)     |
| CI/CD, IaC, deployment strategies                 | [06 – Deployment, CI/CD & release engineering](docs/06-deployment-cicd-and-release.md)            |
| Encryption, secrets, Cognito, compliance patterns | [07 – Security for developers](docs/07-security-for-developers.md)                                |
| CloudWatch, X-Ray, troubleshooting                | [08 – Observability, performance & troubleshooting](docs/08-observability-and-troubleshooting.md) |

---

## Rough checklist before you sit the exam

You should be comfortable **designing and implementing** applications that:

- Use **IAM roles** (not long-lived keys on servers), **least privilege**, and **temporary credentials** (STS).
- Build **serverless** flows with **Lambda**, **API Gateway**, and **event-driven** wiring (SQS, SNS, EventBridge).
- Persist and query data with **DynamoDB** (keys, GSIs, streams, transactions) and **S3** (storage classes, policies, presigned URLs).
- Integrate **asynchronous** work (queues, fan-out, idempotency) and **orchestration** (Step Functions) where appropriate.
- Ship code with **CodePipeline / CodeBuild / CodeDeploy** and repeatable **Infrastructure as Code** (CloudFormation, CDK, SAM).
- Operate with **CloudWatch** metrics and logs, and trace requests with **X-Ray** when debugging.

---

## Code examples

See [`examples/README.md`](examples/README.md) for:

- **boto3** patterns (retries, pagination, DynamoDB, S3 presigning).
- **AWS SAM** / **CloudFormation** snippets.
- **Lambda** handler shapes and environment configuration.

---

## Official resources (bookmark these)

- [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)
- [Exam guide (PDF)](https://d1.awsstatic.com/training-and-certification/docs-dev-associate/AWS-Certified-Developer-Associate_Exam-Guide.pdf)
- [AWS Documentation](https://docs.aws.amazon.com/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)

---

## Suggested hands-on practice

1. Create a **free-tier**–friendly project: API Gateway → Lambda → DynamoDB table; add **SQS** for async processing.
2. Add **X-Ray** tracing and **CloudWatch** log groups with structured JSON logs.
3. Put the app in **CodePipeline** with a **buildspec** / **SAM** template and deploy to a **dev** stage.

Work through the guides, run the examples, and keep the official PDF nearby so domains and percentages stay current. That is a sane way to prep instead of guessing what will show up on the page.
