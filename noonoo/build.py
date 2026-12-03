"""Regenerate ../session.svg with noonoo.

    noonoo --paint terminal.html --font DejaVuSansMono.ttf > terminal.json
    python3 build.py terminal.json ../session.svg

noonoo lays the page out and paints it (text becomes glyph outlines);
paint2svg.py only translates its paint commands into SVG, with each terminal
row in its own group so the rows can appear one after another.
"""
import json, sys
from paint2svg import convert

cmds = json.load(open(sys.argv[1]))
H = int(max(c['height'] for c in cmds if c['op'] == 'fill-rect' and c['height'] < 600))
cmds = [c for c in cmds if not (c['op'] == 'fill-rect' and c['height'] == 600)]  # the 800x600 viewport fill
tops = [52, 76, 100, 136, 160, 184, 208, 244, 268, 304]
delays = [.2, .9, 1.1, 2.0, 2.6, 2.9, 3.2, 4.1, 5.0, 5.8]
css = ('.l{animation:in .01s steps(1,end) both}@keyframes in{from{opacity:0}to{opacity:1}}'
       '@media (prefers-reduced-motion:reduce){.l{animation:none}}')
svg = convert(cmds, 800, H, [(t - 2, t + 22, d) for t, d in zip(tops, delays)], css)
svg = svg.replace('<defs>', f'<defs><clipPath id="win"><rect width="800" height="{H}" rx="12"/></clipPath>', 1)
head, rest = svg.split('</defs>', 1)
open(sys.argv[2], 'w').write(head + '</defs><g clip-path="url(#win)">' + rest.replace('</svg>', '</g></svg>'))
