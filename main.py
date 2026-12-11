#!/usr/bin/env python3
"""Write the Baccarat Rouge 540-inspired home recipe entry.

The program writes the fixed entry text to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable,
defaulting to ``/output`` when the variable is not set. The output
directory is created if it does not exist, the file is written as
UTF-8, and its permissions are set to ``0o644``. Only the Python
standard library is used.
"""

import os
from pathlib import Path


ENTRY = """DIY BR540-INSPIRED EDP (10 ml total, 20% concentrate / 80% 190-proof perfumer's alcohol)
CONCENTRATE (2.00 ml, source: Perfumer's Apprentice/Eden Botanicals):
- 0.70 ml Ambroxan 10% in DPG (airy ambergris spine)
- 0.50 ml Iso E Super (velvety cedarwood halo)
- 0.30 ml Hedione (radiant jasmine lift)
- 0.20 ml Ethyl Maltol 1% in alcohol (burnt spun sugar)
- 0.14 ml Fir Balsam Absolute 10% (resinous pine heart)
- 0.10 ml Virginia Cedarwood EO (dry wood base)
- 0.04 ml Saffron/Safranal 1% (metallic spice top; keep <=0.2% of total)
- 0.02 ml Evernyl 10% (IFRA-safe oakmoss touch)
MIX & DILUTE: Add materials in order above into a clean 10 ml amber spray bottle; swirl 30s. Top with 8.00 ml 95% perfumer's alcohol (SDA-40B); cap and gently invert 10x.
MACERATE: Rest 14-21 days in a cool dark drawer (15-20C); ready when alcohol bite fades into warm sugar-cedar aura.
WEAR & STORE: 1-2 sprays on pulse points/clothes (do not rub); keep cool, dark, upright."""


def main() -> None:
    """Write ENTRY to entry.txt in the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
