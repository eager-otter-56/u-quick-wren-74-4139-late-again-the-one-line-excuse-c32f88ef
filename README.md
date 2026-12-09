[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/eager-otter-56/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/eager-otter-56/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

# Late Again: The One-Line Excuse-Off

Entry (137 chars, one sentence):

> My boss eyed my dripping shoes as I blamed the 8:04 train, then sniffed and said no rain fell—only my burst kitchen pipe, warm and rusty.

3-beat micro-novel: blame the 8:04 train (setup) → boss eyes the dripping shoes and sniffs (reacting second character) → reversal: no rain, only a burst kitchen pipe, landing on the sensory "warm and rusty".

## Diagnosis summary

- Drafted 4+ candidates; first drafts hand-counted at 166–170 chars (over gate) and shortened; all model-claimed counts were hand-verified and found wrong (e.g. Groq gpt-oss claimed 138 for a 139-char line, qwen claimed 143 for a 166-char line).
- Groq gpt-oss-120b and qwen3.8-27b critiqued the pool; consensus: train/boss scene strongest, sensory landing needed strengthening — final line ends on taste/smell "warm and rusty".
- OpenRouter GLM (z-ai/glm-5.3-flash) decisive grid: see api-review record; grid attempts initially hit HTTP 402 in-flight budget exhaustion from parallel builders and were retried sequentially.

Run: `MAKEFUN_OUTPUT_DIR=/output python3 main.py` writes `entry.txt` (0644).
