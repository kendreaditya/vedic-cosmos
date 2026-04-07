#!/usr/bin/env python3
"""
Convert pdftotext output of a Balarama-encoded BBT/ISKCON PDF to clean IAST Unicode.

Mapping table sourced from kosperun/SansConverter (encoding_mappings.py).
The PDF text layer stores Sanskrit IAST diacritics as Latin-1 accented chars
that the Balarama TrueType font visually renders as IAST glyphs. A simple
positional 1:1 character translation recovers proper Unicode IAST.

Devanagari verses use a separate legacy display font (ASCII glyph encoding,
different from Balarama). This script leaves those lines as-is and tags them.
"""
import re
import sys

# Positional mapping: Balarama char -> IAST Unicode char
BALARAM = (
    "ä", "é", "ü", "ÿ", "è", "å", "ñ", "ì", "ï", "ö", "ò", "ë", "ç", "ù", "à",
    "Ä", "É", "Ü", "Ÿ", "È", "Å", "Ñ", "Ì", "Ï", "Ö", "Ò", "Ë", "Ç", "Ù", "À",
)
IAST = (
    "ā", "ī", "ū", "ḷ", "ṝ", "ṛ", "ṣ", "ṅ", "ñ", "ṭ", "ḍ", "ṇ", "ś", "ḥ", "ṁ",
    "Ā", "Ī", "Ū", "Ḷ", "Ṝ", "Ṛ", "Ṣ", "Ṅ", "Ñ", "Ṭ", "Ḍ", "Ṇ", "Ś", "Ḥ", "Ṁ",
)

# Cover-page font extension: a different display font on the title page
# uses A-tilde for long-a. Add as a one-off override.
COVER_EXTRA = {"Ã": "ā"}

_mapping = dict(zip(BALARAM, IAST))
_mapping.update(COVER_EXTRA)
TRANS_TABLE = str.maketrans(_mapping)


# Marker characters that strongly indicate a Devanagari display-font line
# (a separate legacy font from Balarama, where ASCII positions encode
# Devanagari glyphs). These are characters that essentially never appear in
# normal English / IAST commentary text.
DEVA_MARKERS = set(
    "§¨©²ƒ¡«»‹›¥¦³°±µ¶¼½¾∆◊≥ﬂ‚ˆ¯ˆ¢ﬁ"  # Latin-1 + special punctuation
    "ÝŸÓÌÎÊÛÚÆÕª«»¯ÐÞß"                  # uppercase Latin-1 letters used as glyphs
    "{}<>*&/+"                            # structural glyph delimiters
)
# Symbols also common in those lines but legitimate elsewhere
DEVA_STRUCTURAL = set("<>*&/")


def is_devanagari_font_line(line: str) -> bool:
    s = line.strip()
    if len(s) < 6:
        return False

    # Strong signal 1: many marker chars per line
    markers = sum(1 for c in s if c in DEVA_MARKERS)
    if markers >= 2:
        return True

    # Strong signal 2: structural glyph delimiters present
    if any(c in DEVA_STRUCTURAL for c in s) and markers >= 1:
        return True

    # Strong signal 3: uppercase-mid-word camelCase glyph pattern
    # e.g. "TaQaEvel/av*TaMaPare<a"
    letters = [c for c in s if c.isalpha() and ord(c) < 128]
    if letters:
        upper = sum(1 for c in letters if c.isupper())
        if upper / len(letters) > 0.30 and any(c in "</>*&" for c in s):
            return True

    # Strong signal 4: contains the "&&" danda pair (Devanagari verse end)
    if "&&" in s:
        return True

    return False


def convert(text: str) -> str:
    out_lines = []
    for line in text.splitlines():
        if is_devanagari_font_line(line):
            out_lines.append(f"<!-- devanagari verse (legacy font, not decoded): {line.strip()} -->")
        else:
            out_lines.append(line.translate(TRANS_TABLE))
    return "\n".join(out_lines)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: balarama_to_iast.py <input.txt> <output.md>", file=sys.stderr)
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    converted = convert(text)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(converted)
    print(f"✓ Wrote {dst} ({len(converted):,} chars)")
