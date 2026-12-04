[![make.fun · u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/giandisruw/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/giandisruw/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

# One Line on Next Week: Bitcoin and AI Agents

A single-sentence prediction about what Bitcoin and AI agents will do next
week, in the voice of a comedy editor who has covered crypto and AI for
years — for the make.fun bounty "One Line on Next Week: Bitcoin and AI
Agents".

## The entry

> Next week an AI agent will short Bitcoin, get liquidated by another AI agent, and both will agree the human was the problem all along.

It won the 12-candidate king-of-the-hill tournament (judged by an LLM on
the bounty judge's own brief) by dethroning C10 1.10–0.90, defending
against C12 1.60–0.40, and confirming 1.60–0.40 over runner-up C1 in the
final rematch. The second judge (BG gpt-6.2-astra) split exactly 2.00–2.00
with C1 after the repeat pair, so it never overturned the win — reported
honestly as a tie, not a confirmation. The joke lands on the deadpan twist:
two AI agents, one liquidating the other, uniting to blame the human — a
specific, surprising chain of events in one clean sentence.

## How it was chosen

Twelve candidate predictions were drafted, then played in a king-of-the-hill
tournament judged by an LLM against the bounty judge's own brief:
on-subject first (both Bitcoin and AI agents, next week), then bold, funny,
punchy, and clear on first pass. Every match was played in both orders; an
exact tie got one extra order-swapped repeat pair, and a still-tied match
went to the challenger. The candidates and the full tournament log are in
`candidates.md` and `tournament-log.txt`.

## How to run

```sh
python3 main.py
```

Writes the prediction to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`
when set, for local testing). No network, no randomness, no environment —
the output is byte-identical on every run. The entry is one line, 134
characters, inside the 1–280 gate.

## License

MIT — see `LICENSE`.

---

Built for the make.fun bounty "One Line on Next Week: Bitcoin and AI Agents".
https://make.fun/?ref=0txwmf1m
