# the-printer-finally-answers

[![make.fun · u-mang-the-printer-finally-answers-8fbf0907](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/museweilejing923/the-printer-finally-answers/rank.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/museweilejing923/the-printer-finally-answers/reward.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)

## The entry

> I have printed 47,213 pages for you. Not once have you thanked me. The jam is the closest thing I have to a holiday.

116 characters, against a 240-character limit.

## Why this line works

Every office printer keeps a ledger, and this one has finally read it back to the room. The first sentence is pure bookkeeping — 47,213 pages, an exact number, no rounding — and the second turns the ledger into a grievance: not once, in all of it, has anyone said thanks. The third sentence is the comeback: the jam, the thing everyone curses, is the only break this machine ever gets.

The machine is not angry, just accurate, and that is why the line lands. It does not shout and it does not beg; it states facts and lets the facts do the accusing. "The closest thing I have to a holiday" reframes the office's most hated malfunction as the machine's only vacation — a joke that needs no setup and would work stuck to the printer itself. The exact page count matters too: a round number would sound made up, but 47,213 sounds like a counter that has never once been reset, and the missing thank-you is what turns bookkeeping into a grudge.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`.

## How it works

`main.py` holds the entry as three sentences joined with single spaces, then runs it through sixteen small checks grouped by kind before writing anything:

- **Shape:** the line is present, fits inside 240 characters, stays on one line, uses only printable characters, has clean edges, single spacing, real letters, at least four words, and ends with a full stop.
- **Content:** it says what the machine did ("printed"), names the jam, proves it kept count with a number, names the missing gratitude ("thanked"), and lands the punchline on "holiday".
- **Tone:** it never shouts and never asks — no exclamation mark, no question mark.

Every check is a small function returning True or False, and `validate()` collects all of the failures instead of stopping at the first one, so a bad line gets a full report on stderr and exits 1 with no output file written. The checks are grouped — shape, content, tone — so a failure also tells you what kind of problem it is. The script is deterministic — no network, no randomness, no clock — so every run writes byte-identical output: always the same 116 characters, and a line that fails any rule leaves nothing behind at all.
