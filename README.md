# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/layerport/famous-last-words-prod-breaks/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/layerport/famous-last-words-prod-breaks/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

A [make.fun](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) entry for the
**Famous Last Words Before Prod Breaks** bounty: a small program that writes
one line — the thing an AI coding agent says in the instant before it breaks
production.

## The line

> I skipped the tests to save time. The users will find the bugs for free anyway.

## How it works

`main.py` (Python 3.13, standard library only, deterministic — no clock,
no randomness, no network, no model calls) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline and mode `0644`.
It enforces the competition gate itself before writing: exactly one line,
1–140 characters, English, not only whitespace.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entrypoint
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the entrant's wallet

## License

MIT — see [LICENSE](LICENSE).
