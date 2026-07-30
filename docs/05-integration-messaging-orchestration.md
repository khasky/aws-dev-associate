# Integration, messaging & orchestration

## Amazon SQS

**Managed queue.** Producers send messages; consumers **poll** (pull model).

### Essentials

| Concept                     | Meaning                                                                                                                      |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **Visibility timeout**      | After a consumer receives a message, it is **hidden** for this duration; if not deleted, it **reappears** (retry).           |
| **Dead-letter queue (DLQ)** | After **maxReceiveCount** failures, the message moves to a DLQ for inspection. You want this when debugging poison messages. |
| **FIFO queues**             | **Ordering** + **exactly-once processing** semantics (with caveats); **throughput** limits vs standard queues.               |
| **Long polling**            | `WaitTimeSeconds` cuts down empty polls compared with short polling. Prefer it when you can wait a few seconds for messages. |

**Idempotency:** SQS **at-least-once** delivery → your handler may run twice; use **idempotent** writes (conditional updates, deduplication keys).

---

## Amazon SNS

**Pub/sub:** publishers send to a **topic**; **many subscribers** (SQS, Lambda, HTTP, email, …).

**Fan-out pattern:** SNS topic → multiple SQS queues (per consumer type) enables parallel processing with **isolation**.

---

## Amazon EventBridge

**Event bus** with **rules** matching **event patterns** (structure JSON). Targets include Lambda, Step Functions, SQS, SNS, API destinations, etc.

**When to prefer EventBridge over SNS:** **Schema-based** routing, **content filtering**, SaaS integrations, **event archive/replay** (where enabled).

---

## AWS Step Functions

**Orchestration** of distributed work:

- **Standard workflows:** long-running, exactly-once task semantics (details in docs), full execution history.
- **Express workflows:** high-volume, short executions; different pricing and semantics.

**States:** Task (Lambda, ECS, …), Choice, Parallel, Map, Wait, Pass, Fail, Succeed.

For this cert, know when **workflow** state belongs in Step Functions versus **choreography** with only SQS/SNS.

---

## API Gateway + async

The API can **enqueue** to SQS or SNS and return **202** while worker Lambdas handle the work. The caller gets a quick response; heavy work happens elsewhere.

---

## Kinesis (awareness)

- **Data Streams:** real-time, **shards** for throughput; consumers track **checkpoints**.
- **Firehose:** load streams to S3/Redshift/OpenSearch without writing consumer code.

---

## Next

- [Deployment, CI/CD & release engineering](06-deployment-cicd-and-release.md)
