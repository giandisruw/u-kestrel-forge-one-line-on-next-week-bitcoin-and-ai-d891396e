#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry (program/v1).

Writes a single-sentence prediction about what Bitcoin and AI agents will
do next week to /output/entry.txt.

The entry is one fixed sentence, chosen by a king-of-the-hill tournament of
12 candidate predictions judged pairwise by an LLM against the bounty
judge's own brief (on-subject first, then bold, funny, punchy, clear).
See candidates.md and tournament-log.txt for the full bracket.

No network, no randomness, no environment reads beyond OUTPUT_DIR: the
output is fully deterministic and byte-identical on every run.
"""
import os
from pathlib import Path

# Tournament winner C11 (see candidates.md / tournament-log.txt).
# Judge 1 (Caffeine router): dethroned C10 1.10-0.90, defended against C12
# 1.60-0.40, confirmed over runner-up C1 1.60-0.40 in the final rematch.
# Judge 2 (BG gpt-6.2-astra): split exactly 2.00-2.00 after the repeat pair,
# so C11 stands — the challenger never beat it. The joke is the deadpan
# twist: two AI agents, one liquidating the other, uniting to blame the
# human — a specific, surprising chain of events in one clean sentence.
ENTRY = (
    "Next week an AI agent will short Bitcoin, get liquidated by another "
    "AI agent, and both will agree the human was the problem all along."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside the 1-280 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be whitespace-only")
    # The judge's first criterion: the sentence must predict what BOTH
    # Bitcoin and AI agents do next week — an entry missing either subject
    # loses to any on-subject entry, so fail loudly instead of shipping one.
    for subject in ("Bitcoin", "AI agent"):
        if subject not in text:
            raise SystemExit(f"entry is missing required subject: {subject}")
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {target}")


if __name__ == "__main__":
    main()
