# Part C — Decision Memo

## Recommendation: (c) Prompt-engineering only, initially

### Assumptions
1. Launch review is in 3 weeks.
2. Only one A100-80GB is available for two weeks.
3. One native-speaker reviewer covers Hindi + Kannada for 10 hours/week.
4. No external API budget exists.
5. The requirement is casual/conversational style across six languages: Hindi, Kannada, Tamil, Telugu, Bengali and Marathi.
6. There is no existing, validated synthetic casualization dataset supplied with the brief.

### Why this path
Prompt engineering has the lowest implementation and serving risk and can be tested immediately. SFT introduces data-quality and training-time risk. A post-model rewriter introduces additional inference latency, memory use, failure modes and a second model to maintain.

I would therefore use prompt engineering as the first experiment, while keeping SFT as the fallback if prompt-only quality fails the threshold.

### Back-of-envelope reviewer throughput
Assume 200 test prompts split across Hindi and Kannada:
- 100 Hindi + 100 Kannada
- 2 candidate outputs per prompt
- 400 output judgments
- At an assumed 60 seconds/judgment: ~6.7 reviewer hours

This fits within the 10 h/week reviewer budget for a first experiment. The 60-second rate is an explicit planning assumption and must be revised if actual review time differs.

### Day-1 experiment
Create a fixed evaluation set of 200 representative conversational prompts:
- 100 Hindi
- 100 Kannada

For each prompt, compare:
- baseline response
- prompt-engineered response

Ask the native reviewer to score:
1. natural/casual tone
2. meaning preservation
3. grammaticality
4. unwanted textbook/formal tone

Use a simple 1–5 scale plus pairwise preference.

### Success metric
Primary: **≥70% pairwise preference for the prompt-engineered response among reviewed outputs, with no more than 5% meaning-preservation failures.**

The 70% threshold is a decision threshold, not an observed result.

### Kill criterion
If the prompt-engineered version does not reach **60% pairwise preference by the end of the first 10 reviewer-hours**, abandon the prompt-only approach as the sole solution and start a small-data SFT investigation.

### Cost / serving
Prompt engineering requires no model training and adds only prompt-token overhead. Therefore its incremental engineering and GPU training cost is substantially lower than SFT or a second inference-time model. The exact token-cost delta should be measured from the production inference stack before launch.

### Limitations
The reviewer only covers Hindi and Kannada, while launch includes six languages. Therefore the first experiment can validate the approach for two languages, but it cannot prove quality for Tamil, Telugu, Bengali and Marathi. For the remaining four languages, collect additional native-speaker evaluation before making a broad quality claim.

### Follow-up
If prompt engineering succeeds:
- ship it behind a feature flag,
- monitor style-quality and regression metrics,
- expand native-speaker evaluation.

If it fails:
- use the collected preference data to build a small, carefully filtered SFT dataset,
- repeat the same evaluation,
- only consider a ≤1B rewriter if SFT is operationally unsuitable.
