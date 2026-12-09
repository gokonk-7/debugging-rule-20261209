# The One-Sentence Debugging Rule

[![make.fun competition](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) bounty **"The One-Sentence Debugging Rule"** — one debugging rule, one sentence, max 200 characters, naming a real trap and handing over a concrete move.

## The rule

> Your fix works locally but not in prod because prod runs an older build: log the git hash at startup and compare it to the deployed one before you debug a line of code.

(168 characters, one sentence.)

The trap is environment drift: the code you are debugging is not the code that is running. Before opening the source, prove which build production actually runs — a startup log line with the git hash, compared against the deployed hash, settles it in seconds and saves hours of chasing a bug that was already fixed.

## Run

```bash
python3 main.py
```

`main.py` assembles the rule from its trap and move, asserts it is a single sentence of 1–200 characters, and writes it to `/output/entry.txt` (and `./output/entry.txt` for local verification). It prints the rule and its character count. No network, no secrets, no dependencies — Python 3 only.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty — https://make.fun/?ref=sqj6a0rx
