# AI_USAGE.md

## Where AI helped
- Turned the assignment brief into a checklist.
- Helped structure the repository and experiment plan.
- Suggested candidate hypotheses and ways to isolate them.
- Helped draft the decision-memo structure.
- Helped identify places where a metric could be a proxy rather than the actual business/engineering outcome.

## Where AI must not replace evidence
- It must not invent tokenizer benchmark results.
- It must not claim a line in `fertility.py` is a bug without running an isolating experiment.
- It must not invent GPU memory capacity or benchmark-log values.
- It must not invent corpus results.
- It must not fabricate user/native-speaker evaluations.

## Example challenge/rejection
Initial instinct: treat any suspicious-looking tokenizer calculation as a bug.
Challenge: the brief explicitly says at least one suspicious-looking thing is actually fine.
Decision: classify a line only after an isolated before/after experiment.

## Final principle
AI is used as a reasoning and coding assistant. The submitted numerical evidence must come from reproducible commands against the supplied starter kit.
