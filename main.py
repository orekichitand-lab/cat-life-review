"""make.fun competition entry: a cat's one-line review of its human's life choices."""

from pathlib import Path

ENTRY = (
    "You work past dark to pay for a sunbeam you never lie in, "
    "date people who smell like hurry, and only breathe slowly "
    "when I sleep on your chest."
)


def main() -> None:
    """Atomically write the deterministic competition entry to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = output_path.with_name("entry.txt.tmp")
    try:
        temp_path.write_bytes(ENTRY.encode("utf-8"))
        temp_path.replace(output_path)
    except BaseException:
        temp_path.unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    main()
