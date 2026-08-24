# A1 — Real Evaluation Corpus Plan

## Languages
- English
- Hindi
- Kannada
- Tamil

## Corpus design
Use a parallel corpus with the same sentence IDs across languages wherever possible. FLORES-200 is a suitable starting point because it provides multilingual/parallel material, but the exact downloaded subset and license/source must be recorded in the final submission.

## Minimum target
I would use at least 1,000 parallel sentences per language for the first audit, subject to licensing and compute constraints. If a smaller sample is used, report the exact size and explain the statistical limitation.

## Preprocessing
- Preserve Unicode.
- Normalize only documented Unicode variants.
- Do not remove whitespace before computing the whitespace-word denominator.
- Keep sentence alignment IDs.
- Record any filtering.

## Domain caveat
A parallel benchmark corpus does not represent every production domain. Results may differ for product queries, conversational text, code-mixed Hindi/English, names, URLs, emojis, and noisy user-generated text. Therefore the audit can compare tokenizer behavior on the chosen corpus, but it cannot by itself establish production routing quality.

## What it cannot tell us
It cannot establish end-user latency, quality, or production token-cost distribution unless the corpus and workload distribution match production. It also cannot prove that a language should be routed to one model solely from token fertility.
