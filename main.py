"""The Funniest Deadline Excuse — make.fun entry.

The excuse: a laptop that picks 4:59 p.m. — one minute before the
deadline — to install an update, so the whole deadline is spent
watching a progress bar for "important improvements". The joke lands
because the detail is concrete (the exact minute, the quoted update
label) and it sounds like something a real person would actually say,
not a recycled homework excuse.

Reads the single-line excuse from ``excuse.txt`` next to this script
and writes it verbatim to ``$OUTPUT_DIR/entry.txt`` (default
``/output``), stripped of surrounding whitespace. The excuse file is
the single source of truth; this script never hard-codes the text.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    # Strip only the trailing newline / surrounding whitespace so the
    # 97-character entry survives byte-identical into entry.txt.
    excuse = (HERE / "excuse.txt").read_text(encoding="utf-8").strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
