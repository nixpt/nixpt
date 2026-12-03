"""Regenerate ../session-light.svg and ../session-dark.svg from terminal.html.

    python3 build.py [--noonoo PATH] [--font DejaVuSansMono.ttf]

noonoo (built from nixpt/noonoo at the sha in NOONOO_SHA) lays the page out and
paints it as an SVG: text becomes shared glyph outlines, so the picture needs
no font. The page picks its colours with light-dark(), so the two pictures
come from the one terminal.html (`--dark` is the only difference). Each text
line is a `<g id="row-N">`; the style added here makes the session type itself
out, row by row, and the cursor (class `blink` in the page) appears with its row and then blinks.

The output is deterministic: running this twice gives identical bytes.
"""
import argparse
import pathlib
import subprocess
import sys

NOONOO_SHA = "82b0e30"  # nixpt/noonoo main after #63 and #64

# Row 0 is the window title and the last row the footer: always shown. Rows
# 1-10 are the ten terminal lines, revealed at these times (seconds).
DELAYS = [0.2, 0.9, 1.1, 2.0, 2.6, 2.9, 3.2, 4.1, 5.0, 5.8]

HERE = pathlib.Path(__file__).resolve().parent


def style() -> str:
    rules = ".row{animation:in .01s steps(1,end) both}"
    rules += "".join(
        f"#row-{i + 1}{{animation-delay:{d}s}}" for i, d in enumerate(DELAYS)
    )
    rules += "#row-0,#row-11{animation:none}"
    # The cursor appears with its row (the last of the ten lines), then blinks.
    rules += (f".cur{{animation:in .01s steps(1,end) {DELAYS[-1]}s both,"
              f"blink 1.1s steps(1,end) {DELAYS[-1]}s infinite}}"
              "@keyframes blink{0%{opacity:1}50%{opacity:0}}")
    rules += "@keyframes in{from{opacity:0}to{opacity:1}}"
    rules += "@media (prefers-reduced-motion:reduce){.row,.cur{animation:none}}"
    return f"<style>{rules}</style>"


def paint(noonoo: str, font: str, dark: bool) -> str:
    cmd = [noonoo, "--paint-svg", str(HERE / "terminal.html"), "--font", font,
           "--rows", "--blink", "--radius", "12"]
    if dark:
        cmd.append("--dark")
    svg = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()
    rows = svg.count('class="row"')
    if rows != len(DELAYS) + 2:
        sys.exit(f"build.py: expected {len(DELAYS) + 2} text rows, noonoo drew {rows}")
    # noonoo marks the cursor with an SVG animation that starts at once; a
    # CSS animation (see style) lets it wait for its row and respect
    # reduced motion.
    blink = ('><animate attributeName="opacity" values="1;0" keyTimes="0;0.5" '
             'calcMode="discrete" dur="1.1s" repeatCount="indefinite"/></rect>')
    if svg.count(blink) != 1:
        sys.exit("build.py: expected one blinking cursor rect from noonoo")
    svg = svg.replace(blink, ' class="cur"/>')
    head, rest = svg.split(">", 1)  # the opening <svg ...> tag
    return head + ">" + style() + rest + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--noonoo", default="noonoo")
    parser.add_argument("--font", default="/usr/share/fonts/TTF/DejaVuSansMono.ttf")
    args = parser.parse_args()
    for name, dark in (("light", False), ("dark", True)):
        out = HERE.parent / f"session-{name}.svg"
        out.write_text(paint(args.noonoo, args.font, dark))
        print(f"{out.name}: {out.stat().st_size} bytes")


main()
