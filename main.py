"""Write the AI Shorts formula (<=280 chars) to /output/entry.txt."""

import os

FORMULA = (
    "HOOK 0-2s: 06:00 alarm, balance moved; 'My AI farmed while I slept' "
    "(loop: how?). CAPTIONS: word-by-word, bold low-center, highlight "
    "numbers. RETENTION: 2-8s receipts 02:00/03:30/05:00, 8-12s failure "
    "re-hook, end payoff + tomorrow's question. Veo 9:16+TTS+CapCut. "
    "Repeat daily."
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
