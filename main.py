from pathlib import Path

ENTRY = (
    "Bitcoin beats AI stocks in the next 12 months: AI must grow into "
    "its capex and depreciation mountain, while Bitcoin has no earnings to miss, only "
    "scarce supply meeting ETF demand."
)


def main() -> None:
    output = Path("output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
