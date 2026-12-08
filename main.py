#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a one-to-two sentence BTC call for tomorrow (2026-12-09) to
/output/entry.txt: direction, key catalyst, exact invalidation level.

Basis (checked 2026-12-08, ~08:30 CST): BTC ~$47,800-48,000, rebounding
from a $40,800 weekend low (Dec 5-6) after the quantum-computing scare
eased; weekly close reclaimed $46,390; 24h range $45,850-48,750.
"""

from pathlib import Path

ENTRY = (
    "BTC grinds up to $50,000 tomorrow as the quantum-scare short squeeze "
    "keeps unwinding after Saturday's $40,800 washout and the weekly close "
    "reclaimed $46,390. Invalid on a daily close below $46,160 \u2014 that "
    "breaks the reclaim and reopens $44,500."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, f"entry must be 1-400 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    # Exactly two sentences: direction+catalyst, then invalidation.
    sentences = [s for s in text.split(". ") if s.strip()]
    assert len(sentences) == 2, f"entry must be two sentences, got {len(sentences)}"
    assert "$50,000" in text and "$46,160" in text, "call needs target and invalidation"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
