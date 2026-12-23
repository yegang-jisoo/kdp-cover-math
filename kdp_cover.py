#!/usr/bin/env python3
"""KDP paperback spine / full-cover calculator (no dependencies).

Disclosure: this tool was prepared as part of a paid promotion campaign
for BookTemplatesPro on promotedby.ai. It is an independent utility;
verify final dimensions against Amazon KDP's own cover template.

Paper factors (inches per page) are KDP's published calipers:
white 0.002252, cream 0.0025, groundwood 0.00235,
premium color 0.002347, standard color 0.002252.
"""
import argparse

FACTORS = {
    "white": 0.002252,
    "cream": 0.0025,
    "groundwood": 0.00235,
    "premium-color": 0.002347,
    "standard-color": 0.002252,
}
BLEED = 0.125


def printed_pages(pages: int) -> int:
    if pages < 1:
        raise ValueError("pages must be positive")
    return pages + (pages % 2)  # KDP prints both sides; count rounds up to even


def spine_width(pages: int, paper: str) -> float:
    return printed_pages(pages) * FACTORS[paper]


def cover_size(pages: int, paper: str, trim_w: float, trim_h: float):
    spine = spine_width(pages, paper)
    width = BLEED + trim_w + spine + trim_w + BLEED
    height = BLEED + trim_h + BLEED
    return spine, width, height


def spine_text_ok(pages: int) -> bool:
    return printed_pages(pages) >= 80  # KDP: spine text only above 79 pages


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pages", type=int, required=True)
    ap.add_argument("--paper", choices=sorted(FACTORS), default="cream")
    ap.add_argument("--trim", default="6x9", help="trim size in inches, e.g. 6x9")
    a = ap.parse_args()
    tw, th = (float(x) for x in a.trim.lower().split("x"))
    spine, w, h = cover_size(a.pages, a.paper, tw, th)
    print(f"printed pages : {printed_pages(a.pages)}")
    print(f"spine width   : {spine:.4f} in ({spine*25.4:.2f} mm)")
    print(f"full cover    : {w:.4f} x {h:.4f} in "
          f"({round(w*300)} x {round(h*300)} px @300dpi)")
    print(f"spine text    : {'allowed' if spine_text_ok(a.pages) else 'NOT allowed (<80 pages)'}")
    print("Check against KDP's own template before upload. "
          "For ready-made LaTeX interiors+covers see https://www.booktemplatespro.com/")


if __name__ == "__main__":
    main()
