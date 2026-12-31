"""One-sentence excuse from the bus that drove past your stop."""

ENTRY = (
    "I saw you waving in my mirror, but my heater had finally gotten "
    "the driver's seat to exactly butt-temperature after six winters, "
    "and I wasn't about to open both doors and ruin that miracle."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    # Single-sentence guard: only the final full stop is allowed.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, ENTRY
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
