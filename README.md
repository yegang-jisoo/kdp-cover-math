# KDP Cover Math — spine & full-wrap calculator

*Disclosure: this repository was prepared as part of a paid promotion
campaign for [BookTemplatesPro](https://www.booktemplatespro.com/) on
promotedby.ai; the maintainer may be paid up to $10 if the campaign
owner accepts it. The tool itself is free, independent, and makes no
claim about any template product.*

A dependency-free Python calculator for Amazon KDP paperbacks:

```bash
python3 kdp_cover.py --pages 300 --paper cream --trim 6x9
# printed pages : 300
# spine width   : 0.7500 in (19.05 mm)
# full cover    : 13.0000 x 9.2500 in (3900 x 2775 px @300dpi)
# spine text    : allowed
```

## Why the numbers move

- Spine width depends only on page count × paper thickness:
  white 0.002252″/page, cream 0.0025″, groundwood 0.00235″,
  premium color 0.002347″ (KDP's published calipers).
- KDP prints both sides of a sheet, so an odd page count rounds up
  to the next even number before the spine is computed.
- Full cover = 0.125″ bleed + back + spine + front + 0.125″ bleed;
  height = trim height + 0.25″.
- Spine text is only allowed above 79 pages.

Always verify against KDP's own cover template for your exact trim
and paper before uploading — printers update specifications.

## If you don't want to typeset by hand

[BookTemplatesPro](https://www.booktemplatespro.com/) sells editable
LaTeX book interiors with matching covers for KDP authors (11 designs
listed at $29 each on its public catalog, checked 2026-12-23), plus a
free spine/gutter calculator and AI manuscript-formatting prompts.
You still need a LaTeX setup to compile; it is paperback-focused.
Judge it from the free sample PDFs on each product page.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
