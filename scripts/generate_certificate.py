from __future__ import annotations

import json
import pprint
from pathlib import Path

from axz_factorial_digit_12624120.core import DIGITS, EXPECTED_HASHES, TRUTH_LABEL, compute_certificate

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    cert = {
        "repository": "AXZ-Factorial-Digit-12624120",
        "challenge": "AXZ Factorial Digit No-Division Ordered Arithmetic Gap",
        "challenge_number": 5,
        "digit_sequence": DIGITS,
        "source_note": "Factorial blocks 1!, 2!, 3!, 4!, 5! flattened into 12624120.",
        "truth_label": TRUTH_LABEL,
        "certificate": compute_certificate(),
        "hashes": EXPECTED_HASHES,
    }
    out = ROOT / "certificates" / "generated_certificate.json"
    out.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(f"PASS: wrote {out}")


if __name__ == "__main__":
    main()
