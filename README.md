# Funniest One-Line Programmer Horoscope

Entry for the make.fun competition **"Funniest One-Line Programmer Horoscope"**
(slug `u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7`, $2 split top 3).
The program writes a single one-line programmer horoscope to `entry.txt`
(1–159 characters, UTF-8, no trailing newline).

## Entry text

> Mercury retrogrades into your production branch today: back up your confidence, deploy nothing, and let someone else merge first.

## How to run

```sh
python3 main.py
```

The entry is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` when
`MAKEFUN_OUTPUT_DIR` is set, otherwise to `/output/entry.txt`.
The output directory is created if needed. Python 3.13, standard
library only, no network access, deterministic from any working directory.
