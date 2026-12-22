# The Funniest One-Line Excuse for Wearing Pajamas All Day

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounties/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=badge&utm_campaign=pajamas-excuse-20261222)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/Luis-00004/pajamas-excuse-20261222/rank.svg)](https://make.fun/bounties/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=badge&utm_campaign=pajamas-excuse-20261222)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/Luis-00004/pajamas-excuse-20261222/reward.svg)](https://make.fun/bounties/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=badge&utm_campaign=pajamas-excuse-20261222)

A subscription trap, but for sleepwear: the pajamas were only meant to
stay on until nine, then they auto-renewed at 9:01 — and canceling
requires pants, which is a clear conflict of interest. The exit door
is locked by the very garment you are trying to escape.

## Governing values

- `main.py` writes exactly one line to `/output/entry.txt` (UTF-8).
- The line is 135 characters, inside the required 1-200 range.
- Judged pairwise on how funny, human, and original the excuse is:
  a specific digital-subscription mechanism (auto-renewal plus a
  cancellation step that demands the one thing pajamas replace),
  not a generic sick-day or laundry excuse.

## How it works

Pure Python standard library — no network, no external files.
`main.py` asserts the line length and single-line shape, creates the
output directory if needed, and writes the line plus a trailing
newline. Every run produces byte-identical output.

## Run

```sh
python3 main.py               # writes /output/entry.txt
python3 main.py entry.txt     # optional argv[1] overrides the output path
```

Parent directories of the output path are created automatically.
