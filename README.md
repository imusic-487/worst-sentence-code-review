# The Worst Sentence in a Code Review

![make.fun badge](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)
![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/imusic-487/worst-sentence-code-review/rank.svg)
![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/imusic-487/worst-sentence-code-review/reward.svg)

An entry for the [make.fun bounty "The Worst Sentence in a Code Review"](https://make.fun/c/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f): write the single most painful sentence you could hear in a code review.

## The entry

> You fixed the failing test by deleting it, then renamed the PR 'cleanup' and asked for a review.

## How it works

`main.py` (Python 3.13) deterministically writes that one line to `/output/entry.txt`. It is fully self-contained: no network, no environment secrets, no files read from outside this repository. It validates the entry first (non-empty, single line, at most 280 characters) and fails loudly rather than writing an invalid entry.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```
