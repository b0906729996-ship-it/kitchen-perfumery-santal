import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = """Santal-inspired kitchen blend (10 g concentrate)
Top: cardamom oil 0.30 g, bergamot FCF 0.20 g
Heart: iris butter 0.50 g, violet leaf absolute 0.15 g, papyrus oil 0.55 g
Base: sandalwood oil 3.50 g, cedarwood Atlas 1.60 g, Iso E Super 1.80 g, ambroxan 0.40 g, leather accord 0.50 g, Galaxolide musk 0.50 g
Total 10.00 g. Pre-dissolve ambroxan in 1 g of the dilution alcohol below. Warm iris butter gently until liquid, then weigh all into glass, swirl, rest 48 h. Dilute 1.5 g concentrate + 8.5 g perfumer's alcohol (15% parfum); macerate sealed and dark 3 weeks, shaking weekly; chill 24 h, filter if cloudy.
Patch test: 1 drop diluted blend on inner elbow, wait 24 h; stop if redness or itching. External use only; keep from eyes and flame; not for children or pregnancy; check each material's IFRA limit and supplier SDS before skin use.
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        local_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local_out, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
