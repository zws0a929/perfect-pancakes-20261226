#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes entry.

Writes a single cookable recipe line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). The line
carries the flour-to-buttermilk ratio, baking powder plus soda
against buttermilk acid, a rest, pan heat, the bubble flip cue,
and the trick: never press, because the lumps are the lift.
Standard library only.
"""

import os
import stat

# One sentence only: fractions instead of decimals and abbreviations
# without periods keep the single-sentence check unambiguous.
LINE = (
    "Mix 1 cup flour, 1 Tbsp sugar, 1 tsp baking powder, 1/4 tsp soda, "
    "salt; fold 3/4 cup buttermilk, egg, butter till lumpy, "
    "rest 10 min, fry med-low till bubbles pop, flip once, "
    "never press—lumps lift."
)


def check(text: str) -> str:
    """Enforce the gate: one line, one sentence, at most 200 chars."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry is {len(cleaned)} characters")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "http" in cleaned or "@" in cleaned or "\n" in cleaned:
        raise ValueError("entry must be one plain line")
    # Every element the brief demands must survive any future edit:
    # ratio, leavening plus acid, rest, heat, flip cue, and the trick.
    required = (
        "1 cup flour", "3/4 cup buttermilk", "baking powder", "soda",
        "rest 10 min", "med-low", "bubbles pop", "flip once",
        "never press",
    )
    missing = [cue for cue in required if cue not in cleaned]
    if missing:
        raise ValueError(f"entry is missing: {', '.join(missing)}")
    return cleaned


def write_entry(text: str, output_dir: str) -> str:
    """Write the validated line to entry.txt (mode 0644); return path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> None:
    text = check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(text, output_dir)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
