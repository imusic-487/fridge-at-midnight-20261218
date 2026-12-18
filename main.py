"""Write one funny sentence about opening the fridge at midnight."""

import os
from pathlib import Path

LINE = (
    "At midnight I opened the fridge for a snack and found only "
    "ingredients — like asking for a taxi and being handed a treadmill."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if output_dir:
        candidates.append(Path(output_dir) / "entry.txt")
    else:
        candidates.append(Path("/output/entry.txt"))
    candidates.append(Path(__file__).resolve().parent / "entry.txt")
    candidates.append(Path.cwd() / "entry.txt")

    last_error = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
