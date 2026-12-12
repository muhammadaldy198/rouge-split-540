# SPDX-License-Identifier: MIT
"""Local check for the redo13 split-batch recipe: gate, sums, notes, finish."""

import subprocess
import sys

sys.path.insert(0, ".")
from main import TEXT  # noqa: E402


def amount(text, name):
    i = text.index(name)
    j = text.index("ml", i)
    return float(text[text.rindex(" ", 0, j) + 1 : j])


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)  # gate: UTF-8 text 1..1000 chars
    assert TEXT.strip()
    base = ["ambroxan 10% solution", "cedarwood", "fir balsam", "oakmoss", "sugar cane"]
    heart = ["amberwood", "ambergris tincture", "jasmine", "saffron tincture"]
    for note in base + heart:
        assert note in TEXT, note  # all nine public notes present
    assert "perfumer's alcohol" in TEXT and "perfumery supplier" in TEXT
    # proportions recomputed from the shipped text itself
    assert abs(amount(TEXT, "ambroxan 10% solution") - 0.45) < 1e-9
    assert abs(amount(TEXT, "cedarwood") - 0.15) < 1e-9
    assert abs(amount(TEXT, "fir balsam") - 0.12) < 1e-9
    assert abs(amount(TEXT, "oakmoss") - 0.08) < 1e-9
    assert abs(amount(TEXT, "sugar cane") - 0.15) < 1e-9
    base_total = sum(amount(TEXT, n) for n in base)
    assert abs(base_total - 0.95) < 1e-9, base_total
    assert abs(amount(TEXT, "amberwood") - 0.30) < 1e-9
    assert abs(amount(TEXT, "ambergris tincture") - 0.15) < 1e-9
    assert abs(amount(TEXT, "jasmine") - 0.03) < 1e-9
    assert abs(amount(TEXT, "saffron tincture") - 0.07) < 1e-9
    heart_total = sum(amount(TEXT, n) for n in heart)
    assert abs(heart_total - 0.55) < 1e-9, heart_total
    oils = base_total + heart_total
    assert abs(oils - 1.50) < 1e-9
    assert abs(amount(TEXT, "add 8.50ml alcohol") - 8.50) < 1e-9
    assert abs(oils + 8.50 - 10.00) < 1e-9
    assert abs(oils / 10.00 - 0.15) < 1e-9  # dilution holds at 15%
    # practical finish and standalone markers (no incumbent closing clauses)
    for marker in [
        "Patch-test forearm 24h",
        "never either bottle neat on skin",
        "two sprays on pulse points",
        "Store capped, dark, upright",
        "blotter spray ten minutes on",
        "amberwood first, saffron behind it",
        "18-20C",
        "2 weeks",
        "2 more weeks",
    ]:
        assert marker in TEXT, marker
    for banned in ["medicinal (top", "only a sparkle", "smells rounded"]:
        assert banned not in TEXT, banned
    out = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    shipped = open("/output/entry.txt", encoding="utf-8").read()
    assert shipped == TEXT  # entrypoint output is exactly the shipped text
    print(f"OK gate {len(TEXT)} chars; base {base_total:.2f} + heart {heart_total:.2f} = {oils:.2f}ml, +8.50ml = 10.00ml at 15%")


if __name__ == "__main__":
    main()
