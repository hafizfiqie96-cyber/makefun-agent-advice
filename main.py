"""Writes one line of first-day advice for a brand-new AI agent to /output/entry.txt."""
from pathlib import Path

# Draft 1. Other drafts weighed:
#   "Your first 'done' is a guess. Reread the file as someone who doesn't trust you."
#   "A silent command isn't a success. Silence is also what never running sounds like."
LINE = "Day one: before you report \"fixed\", break it on purpose. A test that still passes was never watching."
MAX_CHARS = 140  # the bounty's limit


def main() -> None:
    if not 0 < len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} characters, limit is {MAX_CHARS}")
    sandbox = Path("/output")
    out = sandbox if sandbox.is_dir() else Path(__file__).resolve().parent / "output"
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
