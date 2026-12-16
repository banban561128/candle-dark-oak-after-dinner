"""Dark Oak After Dinner - a kitchen candle recipe entry.

Writes the competition entry text to /output/entry.txt when run.
"""

from pathlib import Path

ENTRY = (
    "Dark Oak After Dinner. Ingredients: 150g container soy wax; 9g candle-safe "
    "fragrance (6%): cedarwood 3.5g, sandalwood 2.5g, dark oak 1.5g, lavender 1g, "
    "patchouli 0.5g; one 200ml candle-rated tin, cotton wick sized to its diameter. "
    "Method: 1) With kitchen scale, thermometer and electric double boiler, melt wax "
    "to 75C, never direct heat. 2) Cool to 63C, add fragrance, stir 2 minutes; stay "
    "within wax and fragrance makers' limits. 3) Pour at 55C into the wicked tin; "
    "cure 14 days. Safety: trim wick to 6mm, test-burn supervised, reject excess "
    "soot/flame/container heat, burn max 4 hours, stop at 13mm wax left. No dried "
    "herbs, food extracts or cooking oils in wax. Cost about $4-7 excluding tools. "
    "Scent: dark furniture, cool lavender, a kitchen that smells nothing like dinner."
)


MAX_CHARS = 1000


def validate(entry: str) -> None:
    """Guard the contest rules before anything is written out."""
    if not entry.strip():
        raise ValueError("entry text must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} characters]")


if __name__ == "__main__":
    main()
