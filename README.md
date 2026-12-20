# text-from-my-dog

[![make.fun](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/WaterRainCat/text-from-my-dog/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/WaterRainCat/text-from-my-dog/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

An entry for the make.fun bounty "The Funniest Text Your Dog Would
Send You": a program that writes the one text a dog with a phone
would actually send.

> hi. you have been gone 11 minutes, which is 77 in my years. the squirrel knows. i barked. bring cheese and we never speak of this.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, single line, 130
characters). To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic and the file mode is 0644.
See `IDEA.md` for the candidate lines and why this one was chosen.

## License

MIT — see `LICENSE`.
