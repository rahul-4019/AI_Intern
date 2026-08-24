# A3 — Corrected Analysis

## Required tokenizer comparison
Run at least:
1. One multilingual/Indic-aware tokenizer.
2. One second tokenizer.

Record exact package/model versions and commands.

## Required denominators
For every language/tokenizer pair calculate:
1. tokens / whitespace word
2. tokens / grapheme cluster
3. tokens / UTF-8 byte
4. tokens / parallel sentence

## Why denominator choice matters
A denominator is meaningful only if it holds approximately comparable units constant across the languages being compared. `tokens / whitespace word` is intuitive but can be distorted by language-specific segmentation and orthographic conventions. `tokens / byte` measures encoding-level efficiency but is not directly a linguistic unit. `tokens / sentence` is useful only when sentences are comparable in length and construction. Grapheme-based normalization is closer to a script-level unit but still does not equal semantic workload.

## Decision rule
The routing/cost metric should be the denominator that matches the operational resource being paid for. For serving cost, the final recommendation should connect token counts to actual model-token billing/compute, not merely to a linguistic statistic.

## Final number
TODO — fill only after running the actual corpus and tokenizers.
