# A4 — Recommendation Memo (≤1 page)

## Recommendation
Do not change routing based on REPORT_v0 until the tokenizer metric has been reproduced on a real multilingual corpus and normalized using a denominator that matches the operational cost question.

## Corrected headline numbers
TODO — insert measured results from the reproducible analysis.

## Routing recommendation
TODO — select the routing recommendation only after the measured results establish whether language-specific tokenization differences are large enough to justify routing.

## Biggest caveat
The evaluation corpus is still a proxy for production. Domain, code-mixing, sentence length, URLs, names and user-generated noise can change tokenizer behavior.

## Production metric
Monitor **actual input/output tokens per completed request by language and route**, together with quality and latency. If the production distribution diverges materially from the evaluation assumptions, revisit the routing decision.

## Evidence requirement
Every number above must link to a command and saved output in the repository.
