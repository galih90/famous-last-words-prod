[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/galih90/famous-last-words-prod/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/galih90/famous-last-words-prod/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

# Famous Last Words Before Prod Breaks

> I just pushed straight to prod on Friday at 4:59 PM — the tests passed on my laptop, so what could possibly go wrong?

## Why this line

Every developer has said some version of this sentence — and every developer
has watched production break minutes later. The line works because it stacks
three very specific, very relatable sins into one breath: a Friday-afternoon
deploy, straight to prod with no safety net, and the classic "works on my
machine" defence. The punchline lands on the first reading because the reader
already knows the answer to "what could possibly go wrong?" — everything.
What makes it sting instead of just amuse is the precision of the setup:
"4:59 PM" and "on my laptop" are concrete details any engineer recognises
instantly, so the overconfidence feels like a quote from a real incident
post-mortem rather than a generic joke. The question at the end invites the
reader to supply the disaster themselves, and every reader can — because
they have lived it.

## Run it

```bash
python3 main.py
```

Prints the line to stdout and writes the exact same bytes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output`).

Python 3, standard library only. No network, no randomness, no clock —
the output is fully deterministic.
