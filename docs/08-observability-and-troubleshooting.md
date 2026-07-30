# Observability, performance & troubleshooting

## Amazon CloudWatch

### Metrics

**Namespace / dimensions:** e.g., `AWS/Lambda` with `FunctionName`. **Custom metrics** via `PutMetricData` (watch **cost** at high cardinality).

**Alarms:** trigger on **threshold**, **missing data** behavior, **composite** alarms.

### Logs

**Log groups** and **streams**; **retention** days configurable.

**Logs Insights:** query language for ad-hoc investigation. Filter by `@message`, parse JSON fields, and so on.

**Embedded metric format (EMF):** JSON logs that **auto-extract** metrics. Handy in Lambda where you want metrics without extra `PutMetricData` calls everywhere.

### Events & operational automation

**EventBridge** can react to **CloudWatch Events** (AWS API activity, scheduled **cron**, …) to trigger **Lambda** for remediation.

---

## AWS X-Ray

**Distributed tracing:** **segments** and **subsegments** show latency across Lambda, HTTP calls, DynamoDB (via SDK instrumentation).

**Lambda:** enable **active tracing**; use **X-Ray SDK** or **OpenTelemetry** (modern path).

**Service map:** dependency graph across services. Use it when you are asking which hop added the latency.

On the exam: X-Ray for **end-to-end** latency across hops; CloudWatch Logs when you need the actual **error text** and stack context.

---

## Common failure modes (developer troubleshooting)

| Symptom                          | Often check                                                                      |
| -------------------------------- | -------------------------------------------------------------------------------- |
| `AccessDeniedException`          | IAM policy, **resource-based** policy, **KMS key policy**, VPC endpoint policies |
| `ThrottlingException` (DynamoDB) | **Hot partition**, wrong capacity mode, need **exponential backoff**             |
| Lambda timeout                   | Downstream slowness, **VPC** cold ENI, **too-short** timeout                     |
| SQS messages reprocessed forever | **Visibility timeout** < processing time; **no DLQ**                             |
| API Gateway 502                  | Lambda **error** or **invalid** response format in proxy integration             |

---

## Performance tuning (practical)

- **DynamoDB:** correct **key design** beats raw “more RCU.”
- **Lambda:** right-size **memory** (affects CPU); **minimize** package size; **connection reuse** for SDK clients outside handler cold path where safe.
- **API Gateway:** **caching** on REST API for read-heavy idempotent GETs (where appropriate).

---

## Well-Architected (sanity check)

If a design choice feels fuzzy, compare it to [AWS Well-Architected](https://aws.amazon.com/architecture/well-architected/): Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability.

---

## Back to start

- [README](../README.md)
