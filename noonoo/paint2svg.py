"""noonoo --paint JSON -> SVG. Glyph contours are deduplicated into <defs>; text lines can be
given a staggered reveal (lines = list of (y_top, y_bottom, delay_s))."""
import json, sys, html

def col(c):
    c = c.lstrip('#')
    if len(c) == 8:
        return '#' + c[:6], int(c[6:], 16) / 255
    return '#' + c, 1.0

def fill(c):
    h, a = col(c)
    return f'fill="{h}"' + (f' fill-opacity="{a:.3f}"' if a < 1 else '')

def rr(x, y, w, h, r):
    tl, tr, br, bl = (r or [0, 0, 0, 0])
    if not any((tl, tr, br, bl)):
        return f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z'
    return (f'M{x+tl:.1f} {y:.1f}H{x+w-tr:.1f}A{tr} {tr} 0 0 1 {x+w:.1f} {y+tr:.1f}V{y+h-br:.1f}'
            f'A{br} {br} 0 0 1 {x+w-br:.1f} {y+h:.1f}H{x+bl:.1f}A{bl} {bl} 0 0 1 {x:.1f} {y+h-bl:.1f}'
            f'V{y+tl:.1f}A{tl} {tl} 0 0 1 {x+tl:.1f} {y:.1f}Z')

def convert(cmds, width, height, lines=(), css=''):
    defs, body, glyphs, clips = [], [], {}, 0
    stack = []
    def line_of(y):
        for i, (a, b, _) in enumerate(lines):
            if a <= y < b:
                return i
        return None
    groups = {}
    out = body
    for c in cmds:
        op = c['op']
        if op == 'fill-rect':
            out.append(f'<path d="{rr(c["x"], c["y"], c["width"], c["height"], c.get("radius"))}" {fill(c["color"])}/>')
        elif op == 'fill-polygon':
            pts = ' '.join(f'{p["x"]:.1f},{p["y"]:.1f}' for p in c['points'])
            out.append(f'<polygon points="{pts}" {fill(c["color"])}/>')
        elif op == 'fill-ring':
            o, i = c['outer'], c['inner']
            d = rr(o['x'], o['y'], o['width'], o['height'], c.get('outer-radius')) + rr(i['x'], i['y'], i['width'], i['height'], c.get('inner-radius'))
            out.append(f'<path d="{d}" fill-rule="evenodd" {fill(c["color"])}/>')
        elif op == 'fill-contours':
            pts = [p for ct in c['contours'] for p in ct]
            ox = min(p['x'] for p in pts); oy = min(p['y'] for p in pts)
            d = ''.join('M' + 'L'.join(f'{p["x"]-ox:.2f} {p["y"]-oy:.2f}' for p in ct) + 'Z' for ct in c['contours'])
            gid = glyphs.get(d)
            if gid is None:
                gid = glyphs[d] = f'g{len(glyphs)}'
                defs.append(f'<path id="{gid}" d="{d}"/>')
            use = f'<use href="#{gid}" x="{ox:.2f}" y="{oy:.2f}" {fill(c["color"])}/>'
            li = line_of(oy)
            (groups.setdefault(li, []) if li is not None else out).append(use)
        elif op == 'draw-text':
            out.append(f'<text x="{c["x"]:.1f}" y="{c["y"]:.1f}" font-size="{c.get("font-size", 16)}" {fill(c["color"])} font-family="monospace">{html.escape(c["text"])}</text>')
        elif op == 'fill-gradient':
            clips += 1; gid = f'gr{clips}'; g = c['geometry'] if 'geometry' in c else c
            stops = ''.join(f'<stop offset="{s["offset"]}" stop-color="{col(s["color"])[0]}" stop-opacity="{col(s["color"])[1]:.3f}"/>' for s in c['stops'])
            if g.get('kind') == 'radial':
                defs.append(f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{g["center"]["x"]}" cy="{g["center"]["y"]}" r="{max(g["radius"]["x"], g["radius"]["y"])}">{stops}</radialGradient>')
            else:
                defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{g["from"]["x"]}" y1="{g["from"]["y"]}" x2="{g["to"]["x"]}" y2="{g["to"]["y"]}">{stops}</linearGradient>')
            out.append(f'<rect x="{c["x"]}" y="{c["y"]}" width="{c["width"]}" height="{c["height"]}" fill="url(#{gid})"/>')
        elif op == 'box-shadow':
            clips += 1; fid = f'sh{clips}'
            defs.append(f'<filter id="{fid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{c["blur"]/2:.1f}"/></filter>')
            out.append(f'<path d="{rr(c["x"], c["y"], c["width"], c["height"], c.get("radius"))}" {fill(c["color"])} filter="url(#{fid})"/>')
        elif op == 'push-layer':
            attrs = f' opacity="{c["alpha"]}"' if c.get('alpha', 1) < 1 else ''
            if c.get('clip'):
                clips += 1; k = c['clip']; cid = f'cl{clips}'
                defs.append(f'<clipPath id="{cid}"><rect x="{k["x"]}" y="{k["y"]}" width="{k["width"]}" height="{k["height"]}"/></clipPath>')
                attrs += f' clip-path="url(#{cid})"'
            out.append(f'<g{attrs}>'); stack.append('layer')
        elif op == 'push-transform':
            m = c['matrix']; out.append(f'<g transform="matrix({" ".join(str(v) for v in m)})">'); stack.append('t')
        elif op in ('pop-layer', 'pop-transform'):
            out.append('</g>'); stack.pop()
        elif op == 'draw-image':
            pass  # no images in this page
    for li in sorted(groups):
        body.append(f'<g class="l" style="animation-delay:{lines[li][2]}s">' + ''.join(groups[li]) + '</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
            + (f'<style>{css}</style>' if css else '') + '<defs>' + ''.join(defs) + '</defs>' + ''.join(body) + '</svg>')
