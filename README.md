# Name the Final Boss

[![make.fun competition](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/indra260/name-the-final-boss/rank.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/indra260/name-the-final-boss/reward.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)

An entry for the make.fun competition
[Name the Final Boss](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d):
a program that writes one name to `/output/entry.txt` — the name of a
video game's final boss, and nothing else.

## The name

> Vexhar, the Unmade

18 characters, 3 words, inside the 1–60 gate. The name is written
against the judge's brief, in the brief's own order:

1. **A boss name, nothing else.** Three words, no sentence, no slogan,
   no explanation.
2. **Epic.** "Vexhar" is an invented name with hard consonants that lands
   when said aloud; "the Unmade" carries weight and threat — a thing that
   was unmade, or that unmakes.
3. **Memorable.** Two beats, easy to repeat days later: a strange name,
   then an epithet that sticks.
4. **Fits a final boss.** It hints at scale and menace without explaining
   itself — the last encounter's title, not a description.
5. **Fresh.** An invented name rather than a blend of familiar fantasy or
   sci-fi name parts; "the Unmade" is an epithet, not a recycled title.

## Layout

- `main.py` — the entrypoint (Python 3, standard library only). It writes
  the name to `/output/entry.txt`, deterministically: no network, no
  randomness, no environment reads, byte-identical on every run.
- `LICENSE` — MIT
