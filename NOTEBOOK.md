# Chronological Lab Notebook

## Day 1 — Read the brief and define the audit plan
### Hypothesis
The existing report may contain both implementation-level and conceptual errors, and the serving conclusions may depend on a column being interpreted incorrectly.

### Experiment
1. Run the original tokenizer script unchanged.
2. Capture its exact output.
3. Run targeted micro-tests for every suspected code issue.
4. Inspect the benchmark log schema and reproduce every headline number in REPORT_v0.md.

### Result
Pending starter-kit files.

### Revision
Do not make any claim until the exact command, before/after result, and effect size are recorded.

---

## Day 2 — Tokenizer corpus
### Hypothesis
The tiny English/Hindi smoke-test corpus is insufficient for a cross-language routing decision.

### Experiment
Build a documented multilingual corpus containing English, Hindi, and at least two Dravidian languages. Record language, domain, sentence count, preprocessing, and limitations.

### Result
Pending corpus selection and download/preparation.

### Revision
Use the same parallel sentence units across languages wherever possible so that comparisons are interpretable.

---

## Day 3 — Metric audit
### Hypothesis
A token count divided by whitespace words may not hold a comparable unit constant across scripts/languages.

### Experiment
Compute token counts using at least two tokenizers and normalize by multiple denominators: whitespace word, grapheme cluster, UTF-8 byte, and parallel sentence.

### Result
Pending actual tokenizer runs.

### Revision
Choose the denominator that best corresponds to the operational decision being made, rather than the denominator that produces the most convenient ranking.

---

## Day 4 — Serving reconciliation
### Hypothesis
The long-context throughput anomaly and the claimed batch-48 throughput may result from confusing generated-token throughput with a different column such as request throughput or a latency-derived field.

### Experiment
Reproduce every Section 2 headline from `bench_log.csv`, then calculate independent goodput from prompt/output token counts and timing.

### Result
Pending actual benchmark log.

### Revision
The final explanation must cite exact rows and columns.

---

## Day 5 — Decision memo
### Hypothesis
Under a 3-week launch constraint, prompt engineering has the lowest delivery risk, while a small SFT/re-writer path can be a follow-up if prompt-only quality fails.

### Experiment
Run a day-1 controlled evaluation on Hindi and Kannada using native-speaker review, comparing current prompting with the proposed prompt.

### Result
Pending human evaluation.

### Revision
Use the numeric threshold and kill criterion in Part C to decide whether to continue.
