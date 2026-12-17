"""The Cold-Email Subject Line Formula — writes formula + example to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Name]: [Competitor] cut [pain metric] in [time]; want [Company]'s version?\n"
    "Example: Maya: Loopwire cut checkout abandonment 38% in 6 weeks; want Northwind's version?"
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


# Entry point: write the formula exactly as judged.
if __name__ == "__main__":
    main()
