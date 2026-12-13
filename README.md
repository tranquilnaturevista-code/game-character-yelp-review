# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun bounty](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/tranquilnaturevista-code/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/tranquilnaturevista-code/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the make.fun bounty [Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one Yelp-style review line
(161 characters, inside the 1-199 character UTF-8 gate, no
trailing newline) to `/output/entry.txt`:

> ★★☆☆☆ He whistles, I gallop across the kingdom, he rides me off a cliff to save forty seconds, then whistles again. I'm not his horse; I'm fast travel with legs.

The reviewer is not the hero but the mount: whistled for, galloped
across the kingdom, ridden off a cliff to save forty seconds, then
whistled for again. Two frosty stars carry the verdict, the
whistle-gallop-cliff-whistle rhythm is the complaint, and the last
clause renames the horse as what the player treats it as. The
program validates the line against the gate before writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
