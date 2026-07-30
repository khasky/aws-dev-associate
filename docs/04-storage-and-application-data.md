# Storage & application data

## Amazon S3

S3 is **object storage**. Bucket names are **globally unique**; objects are **key-value** pairs plus metadata.

### Security & access

- **Bucket policies** (resource-based) and **IAM policies** (identity-based).
- **Block Public Access** should stay **on** unless you have a deliberate public website use case (often **S3 static website** or **CloudFront** origin).

### Presigned URLs

Generate time-limited **GET** or **PUT** URLs so clients upload or download **without** AWS credentials. Typical use: browser uploads straight to S3.

See [examples/s3_presign.py](../examples/s3_presign.py).

### Storage classes & lifecycle

- **S3 Standard:** frequent access.
- **S3 Intelligent-Tiering:** automatic cost optimization when access patterns unknown.
- **S3 Glacier** classes: archive; **retrieval** time and **minimum storage duration** matter for cost.

**Lifecycle rules** transition or expire objects (e.g., logs → IA → Glacier).

### Event notifications

S3 can publish to **SNS**, **SQS**, or **Lambda** on `ObjectCreated` and similar events. That is the usual hook for **event-driven** pipelines.

---

## Amazon DynamoDB

**NoSQL** key-value and document store. You can get **single-digit millisecond** latency at scale if your access pattern matches how you modeled the table; scenario questions often hinge on partition and sort keys.

### Keys

- **Partition key** (required): determines **partition** for sharding.
- **Sort key** (optional): enables **range queries** within a partition.

**Hot partitions** happen when one key gets most of the traffic. Model and partition keys so load spreads out.

### Secondary indexes

- **GSI:** alternate partition/sort key; **eventually consistent** replication.
- **LSI:** same partition key as base table, different sort key; **must** be created **at table creation** time.

### Consistency

- **Eventually consistent** reads (default): cheaper, may repeat stale read shortly after write.
- **Strongly consistent** reads: higher latency/cost; use when you must read your writes immediately.

### Capacity modes

- **On-demand:** pay per request; no capacity planning.
- **Provisioned:** set RCU/WCU; use **auto scaling** where appropriate.

### Streams & integrations

**DynamoDB Streams** capture item-level changes; consumers include **Lambda** and **Kinesis Data Streams** (integration pattern). Useful for **CDC**, **audit**, **fan-out**.

### Transactions

**TransactWriteItems** / **TransactGetItems** give **all-or-nothing** groups of operations. Useful when you need **idempotent** logic across multiple items.

---

## RDS & caching (developer-level)

- **RDS:** relational (MySQL, Postgres, …); **Multi-AZ** for HA; application uses **connection pooling** (RDS Proxy is a common pattern).
- **ElastiCache (Redis/Memcached):** offload session or hot reads; **cache invalidation** is your responsibility.

Developer Associate often tests **when** to use DynamoDB vs RDS vs cache, not DBA-level tuning.

---

## Next

- [Integration, messaging & orchestration](05-integration-messaging-orchestration.md)
