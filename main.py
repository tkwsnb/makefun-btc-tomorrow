from pathlib import Path

MARKET_CONTEXT = (
    "Bitcoin trades near $47,500 after fading from the $48,000 shelf it tested overnight, "
    "and tomorrow's close hinges on whether buyers defend $47,000 into thin books."
)

PRICE_CALL = (
    "Call: $48,200 at tomorrow's close, range $46,000-$49,500, confidence 50% — "
    "the flush bounce still has legs, but momentum is fading and a thin book cuts both ways."
)

ENTRY_TEXT = " ".join((MARKET_CONTEXT, PRICE_CALL))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
