# The Office One-Liner Open — Entry

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/b/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Kopler12/kopler-office-one-liner-open/rank.svg)](https://make.fun/b/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/Kopler12/kopler-office-one-liner-open/reward.svg)](https://make.fun/b/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

A single, sharp joke about office life, delivered by a tiny Python program.

## The line

> I told HR I was burning out, so they booked me a mandatory resilience webinar at 6 p.m. — cameras on, pre-read attached, attendance tracked.

The humour is in the cure being the disease: the help for burnout arrives as
one more tracked, after-hours obligation, complete with homework. It is
squarely about working life — HR, burnout, webinars, and attendance — and it
sounds like something a real coworker would say over the office coffee.

## How it works

`main.py` at the repository root writes exactly that one line, as UTF-8 text,
to `/output/entry.txt`, creating the output directory if needed. The text is
140 characters, well within the competition gate of 1 to 280 characters.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
