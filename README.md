# The One-Sentence Dev Horror Story

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/maelaozera/dev-horror-story-20261210/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/maelaozera/dev-horror-story-20261210/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the [make.fun](https://make.fun) bounty
**The One-Sentence Dev Horror Story** — one horror story for developers,
told in a single sentence of no more than 200 characters.

## The story

> At midnight the rollback failed, because its only dependency was the database the Friday deploy had just corrupted.

The nightmare is real and layered: a Friday deploy corrupts the database,
and the one escape hatch — the rollback — turns out to depend on the very
database that was just destroyed. There is no way back, only a long night.

## Run it

```sh
python3 main.py
```

This writes the story to `/output/entry.txt` (one sentence, 115 characters).
