[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/afox63375-maker/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/afox63375-maker/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

# Early Warning System

A one-line entry for the make.fun bounty "The Funniest One-Line Text
From Your Cat at 3 A.M." — the message a cat sends its human in the
middle of the night.

## The concept

The text works in three beats, all in flat lowercase cat-texting voice:
an urgent "wake up", a confession that withholds the one detail the
human actually needs (which shoe), and a shameless reframe of the
whole incident as a helpful early warning system. It is specific to
3 A.M. cat behaviour — the vomit, the missing information, the total
absence of remorse — rather than a generic cat meme.

## Running it

```sh
python3 main.py
```

The program (Python standard library only) writes exactly one line of
text, well under the 120-character limit, to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` when that environment variable is set, and to
`/output/entry.txt` otherwise. The output directory is created if it
does not exist yet, and the line is the same on every run.
