#!/usr/bin/env python3
"""3-Ingredient Home Recipe entry runner.

Writes the single locked recipe line (151/160 chars) to /output/entry.txt,
exactly as judged: one line, no trailing newline, gate 1-160 chars.

Recipe: chicken thighs + honey + soy only. The trick is the low-heat
honey-soy glaze: skin-down sear till shattering, then glaze on low heat
so the honey lacquers instead of burning. Result reads like a $28
izakaya plate for $3.
"""

from pathlib import Path

ENTRY = (
    "Chicken thighs, honey, soy: sear skin-down till shattering, "
    "glaze with honey and soy on low heat till sticky and lacquered. "
    "A $28 izakaya plate for $3."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert "\n" not in text, "entry must be a single line"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
