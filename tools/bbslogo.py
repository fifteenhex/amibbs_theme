#!/usr/bin/env python3
"""Colour a plain ASCII logo for _includes/amibbs/logo.txt.

    tools/bbslogo.py art.txt --sig iNT > _includes/amibbs/logo.txt

Draw the logo by hand (or with figlet) in plain characters, oldskool
style. This shades it row by row from white down to blue, like a copper
gradient, underlines it with a rule that fades out at both ends and puts
the artist's tag under the right-hand end. --plain prints the result
without colour, for a look in a terminal.
"""
import argparse
import html
import sys

# ANSI colour classes from amibbs.css, top row to bottom
GRADIENT = ["a15", "a15", "a11", "a11", "a3", "a9", "a4"]
RULE = "a5"
SIG = "a8"


def span(cls, text, plain):
    if plain:
        return text
    text = html.escape(text, quote=False)
    if not text.strip():
        return text
    return '<span class="%s">%s</span>' % (cls, text)


def rule(width):
    ends = "- -- --- "
    return ends + "-" * max(0, width - 2 * len(ends)) + ends[::-1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("art", help="file with the logo in plain text, - for stdin")
    ap.add_argument("--sig", help="artist's tag under the rule")
    ap.add_argument("--plain", action="store_true", help="no colour")
    a = ap.parse_args()

    f = sys.stdin if a.art == "-" else open(a.art, encoding="utf-8")
    art = [l.rstrip() for l in f.read().rstrip("\n").split("\n")]
    width = max(len(l) for l in art)

    out = []
    for r, line in enumerate(art):
        cls = GRADIENT[min(r * len(GRADIENT) // len(art), len(GRADIENT) - 1)]
        out.append(span(cls, line, a.plain))
    out.append(span(RULE, rule(width), a.plain))
    if a.sig:
        out.append(" " * (width - len(a.sig) - 4) + span(SIG, a.sig, a.plain))
    print("\n".join(out))


if __name__ == "__main__":
    main()
