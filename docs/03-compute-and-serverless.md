# Compute & serverless for developers

## AWS Lambda

Lambda runs your code when events arrive. You do not manage servers: you upload a **deployment package** (zip or container image), set memory, timeout, and an **execution role**.

### Key facts

| Topic           | What to know                                                                                                     |
| --------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Invocation**  | Sync (RequestResponse), async (Event), poll-based (e.g., SQS trigger)                                            |
| **Concurrency** | Account/region limits; **reserved concurrency** caps a function; **provisioned concurrency** reduces cold start  |
| **Cold start**  | Init time + first request latency; mitigations include smaller packages, ARM (Graviton), provisioned concurrency |
| **Layers**      | Share libraries across functions; not a substitute for good packaging discipline                                 |
| **Dead-letter** | For async, failed invokes can go to **SQS** or **SNS** DLQ (configure on function)                               |

### Environment variables

Use for **non-secret** config (table names, feature flags). For secrets, use **Secrets Manager** or **SSM Parameter Store** (SecureString) with IAM permission. Do not put secrets in plaintext env vars or commit them.

### VPC

Lambdas can run **inside a VPC** to reach private RDS/ElastiCache. Trade-off: **ENI** setup can increase cold start; use **VPC endpoints** for AWS APIs when possible to avoid NAT costs and improve security.

---

## API Gateway

Two main families (know the difference at a high level):

- **REST API (API Gateway v1):** Mature feature set; **request/response** mapping, **usage plans & API keys**, **caching**.
- **HTTP API (API Gateway v2):** Lower latency/cost for many HTTP use cases; integrates with JWT authorizers, OIDC.

**Integration types:** Lambda proxy (pass full request), HTTP proxy, mock.

**Stages & deployments:** Changes go through **deployments** to **stages** (`dev`, `prod`). **Canary** releases can shift traffic gradually (where supported).

**Throttling:** Account and per-method limits; return `429` when exceeded. Clients should **back off** and retry.

---

## Elastic Beanstalk (developer angle)

Elastic Beanstalk is PaaS-style deployment for web apps (Tomcat, Node, Python, and so on). You upload code; Beanstalk manages **capacity**, the **load balancer**, and **rolling** or **immutable** deployments.

On the exam it usually shows up as “minimal ops,” an **existing** web app, or a quick path onto AWS. Questions often pit Beanstalk against raw EC2 or containers.

---

## Containers (awareness)

- **ECS / Fargate:** Run containers without managing EC2 for Fargate; task definitions, services, load balancers.
- **EKS:** Kubernetes control plane managed by AWS. Heavier ops than Fargate; the Associate exam may mention concepts, not cluster admin deep dives.

---

## Step Functions (short intro)

Visual **workflow orchestration** for Lambda and other integrations. **Standard** vs **Express** workflows differ in duration, pricing, and semantics. Standard fits long-running flows where you want full execution history.

See [Integration, messaging & orchestration](05-integration-messaging-orchestration.md).

---

## App Runner (awareness)

You point it at a **container image or source repo** and get a managed HTTPS service with autoscaling. Less setup than hand-rolling ECS; fewer controls than running ECS yourself.

---

## Next

- [Storage & application data](04-storage-and-application-data.md)
