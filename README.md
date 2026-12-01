# Standup Alibi Sprint

[![Standup Alibi Sprint](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/cryoras/makefun-standup-alibi/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/cryoras/makefun-standup-alibi/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

> I missed morning standup because the plumber handed me a wrench and said he'd be right back, which was apparently his two weeks' notice.

Run with Python 3; no dependencies or network access are needed:

```sh
python3 main.py
```

The program creates `/output` if needed and writes the 136-character entry to `/output/entry.txt` as UTF-8 without a trailing newline. Every run produces identical bytes.

For local testing, override the destination with a path inside this repository:

```sh
OUTPUT_PATH=.local-output/entry.txt python3 main.py
```

See [candidates.md](candidates.md) for all 18 candidates, their scores, and the selection rationale.
