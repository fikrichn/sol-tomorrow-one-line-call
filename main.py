from pathlib import Path

# Direction plus an invalidation level, so the call can actually be graded.

ENTRY = "SOL grinds lower toward $58.50 tomorrow after sellers rejected $63 — the tape stays heavy; a daily close back above $62 kills the call."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
