from __future__ import annotations

import json
from pathlib import Path

from axz_square_digit_149162536.core import DIGITS, EXPECTED_HASHES, TRUTH_LABEL, compute_certificate

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    cert = {
        "repository": "AXZ-Square-Digit-149162536",
        "challenge": "AXZ Square Digit No-Division Ordered Arithmetic Gap",
        "challenge_number": 6,
        "digit_sequence": DIGITS,
        "source_note": "Square blocks 1^2, 2^2, 3^2, 4^2, 5^2, 6^2 flattened into 149162536.",
        "truth_label": TRUTH_LABEL,
        "certificate": compute_certificate(),
        "hashes": EXPECTED_HASHES,
    }
    out = ROOT / "certificates" / "generated_certificate.json"
    out.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print(f"PASS: wrote {out}")


if __name__ == "__main__":
    main()
