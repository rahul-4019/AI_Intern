# B1–B4 — Capacity Reconciliation

## B1
### (a) KV-cache bytes per token
Formula:

`2 × number_of_layers × number_of_KV_heads × head_dimension × bytes_per_element`

Fill with the exact model-spec values.

### (b) Approximate maximum concurrent 4096-token sequences
Formula:

`usable_KV_cache_bytes / (KV_bytes_per_token × 4096)`

Then compare the estimate with the observed batch/sequence behavior in `bench_log.csv`.

**Measured result:** TODO

## B2 — Long-context throughput anomaly
Identify the prompt=3584 rows in `bench_log.csv`.

Required evidence:
- exact row identifiers
- batch size
- prompt tokens
- generated tokens
- elapsed time
- reported throughput columns
- independently calculated throughput/goodput

**Mechanism:** TODO — must be tied to the observed columns.

**Proposed change:** TODO — include predicted quantitative effect and explain how the prediction follows from the bottleneck.

## B3 — REPORT_v0 misreading
The brief explicitly says the longer-prompt conclusion and batch-48 ≈3200 tok/s conclusion come from the same misreading of one column.

Do not guess the column. Inspect the log and reproduce the two claims.

### Batch-24 long-prompt goodput
Derive it in two independent ways:
1. From total generated tokens / elapsed time.
2. From the log's relevant request/token/time quantities.

**Result:** TODO

### What the report should have said
TODO — write after reconciliation.

## B4
Choose one serving-stack counter/metric that directly tests the B2 mechanism.

**Counter:** TODO

**Expected value:** TODO

**Reason:** It should rise/fall in the direction predicted by the proposed mechanism.
