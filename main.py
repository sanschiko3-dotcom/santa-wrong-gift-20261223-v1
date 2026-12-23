import os
from pathlib import Path

LINE = "In my defense, your kid asked for 'something loud that annoys Dad,' so the drum kit was not a mistake, it was excellent listening."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
