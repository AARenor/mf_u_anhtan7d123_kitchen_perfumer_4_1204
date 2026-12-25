import os
import sys
from pathlib import Path

TEXT = "Rain ticks the kitchen window; the scale settles at 10.0g. Top bergamot .3g/cardamom .2g; heart iris 1g/ambrox .2g; base sandalwood 6g/leather .5g/musk 1.8g. Dilute 1:9, shake, macerate 14d; patch-test 24h. The empty spoon still smells of smoke."

def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))

def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)

if __name__ == "__main__":
    main()
