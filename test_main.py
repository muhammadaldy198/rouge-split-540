# SPDX-License-Identifier: MIT
"""Local check for the redo13 split-batch recipe: gate, sums, notes, finish."""

import re
import subprocess
import sys

sys.path.insert(0, ".")
from main import TEXT  # noqa: E402


def amounts(text):
    return [float(x) for x in re.findall(r"([0-9]+\.[0-9]+)ml", text)]


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)  # gate: UTF-8 text 1..1000 chars
    assert TEXT.strip()
    for note in [
        "ambroxan 10% solution",
        "cedarwood",
        "fir balsam",
        "oakmoss",
        "sugar cane",
        "amberwood",
        "ambergris tincture",
        "jasmine",
        "saffron tincture",
    ]:
        assert note in TEXT, note  # all nine public notes present
    assert "perfumer's alcohol" in TEXT and "perfumery supplier" in TEXT
    # measured amounts in shipped order: base 5, heart-top 4, alcohol top-up
    vals = amounts(TEXT)
    assert vals[:5] + vals[6:10] == [0.45, 0.15, 0.12, 0.08, 0.15, 0.30, 0.15, 0.03, 0.07], vals
    base_total = sum(vals[:5])
    heart_total = sum(vals[6:10])
    assert abs(base_total - 0.95) < 1e-9, base_total
    assert abs(heart_total - 0.55) < 1e-9, heart_total
    oils = base_total + heart_total
    assert abs(oils - 1.50) < 1e-9
    tail = re.findall(r"[0-9]+\.[0-9]+ml", TEXT.split("add ")[1])
    assert float(tail[0][:-2]) == 8.50
    assert abs(oils + 8.50 - 10.00) < 1e-9
    assert abs(oils / 10.00 - 0.15) < 1e-9  # dilution holds at 15%
    for marker in [
        "Patch-test forearm 24h",
        "never either bottle neat on skin",
        "two sprays on pulse points",
        "Store capped, dark, upright",
        "Blotter check settles it: ten minutes on",
        "amberwood reads first, saffron behind",
        "18-20C",
        "2 weeks",
        "2 more weeks",
    ]:
        assert marker in TEXT, marker
    for banned in ["only a sparkle", "smells rounded"]:
        assert banned not in TEXT, banned
    out = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    shipped = open("/output/entry.txt", encoding="utf-8").read()
    assert shipped == TEXT  # entrypoint output is exactly the shipped text
    print(f"OK gate {len(TEXT)} chars; base {base_total:.2f} + heart {heart_total:.2f} = {oils:.2f}ml, +8.50ml = 10.00ml at 15%")


if __name__ == "__main__":
    main()
