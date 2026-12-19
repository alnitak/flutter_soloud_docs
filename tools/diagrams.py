#!/usr/bin/env python3
"""Draws the concept diagrams of the docs, each as a light and a dark SVG.

One style for all: the same shapes, type and palette. The two themes differ
only in the colours of the <style> block. Output: docs/img/diagrams/.

usage: python3 tools/diagrams.py [name ...]     (no name: all of them)

To add a diagram, write a function that returns an Svg and add it to
DIAGRAMS. To change one, change its function and run the script again: do
not edit the .svg files by hand.
"""
import math
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'docs' / 'img' / 'diagrams'

THEMES = {
    'light': dict(surface='#ffffff', border='#e3e3e3', node='#f5f7fa', nstroke='#c5cbd3',
                  text='#191919', sec='#666666', accent='#257de0', abg='#e7f1fd',
                  edge='#7b8492', s2='#f47230', s3='#00b894', grid='#ececec'),
    'dark': dict(surface='#191919', border='#343434', node='#242628', nstroke='#4b4f55',
                 text='#efefef', sec='#9c9c9c', accent='#338ced', abg='#1b2e45',
                 edge='#8b8f96', s2='#e76624', s3='#00a888', grid='#2b2b2b'),
}

SANS = 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def rich(s):
    """`code` becomes a monospace tspan."""
    out, mono = [], False
    for part in s.split('`'):
        if part:
            out.append(f'<tspan class="c">{esc(part)}</tspan>' if mono else esc(part))
        mono = not mono
    return ''.join(out)


class Svg:
    def __init__(self, w, h, label):
        self.w, self.h, self.label, self.items = w, h, label, []

    def add(self, s):
        self.items.append(s)

    def text(self, x, y, s, cls='s', anchor='start'):
        self.add(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{rich(s)}</text>')

    def box(self, x, y, w, h, lines, accent=False, dashed=False, rx=8):
        """lines: (class, text) pairs, centred in the box."""
        cls = 'node acc' if accent else 'node'
        if dashed:
            cls += ' dash'
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>')
        lh = 17
        y0 = y + h / 2 - lh * (len(lines) - 1) / 2 + 4.5
        for i, (c, t) in enumerate(lines):
            self.text(x + w / 2, round(y0 + i * lh, 1), t, c, 'middle')

    def edge(self, x1, y1, x2, y2, dashed=False, curve=True, label=None, lpos=None):
        cls = 'edge dash' if dashed else 'edge'
        if curve and y1 != y2 and x1 != x2:
            mx = (x1 + x2) / 2
            d = f'M{x1} {y1}C{mx} {y1} {mx} {y2} {x2} {y2}'
        else:
            d = f'M{x1} {y1}L{x2} {y2}'
        self.add(f'<path d="{d}" class="{cls}" marker-end="url(#ah)"/>')
        if label:
            lx, ly = lpos or ((x1 + x2) / 2, (y1 + y2) / 2 - 6)
            self.text(lx, ly, label, 's', 'middle')

    def render(self, theme):
        c = THEMES[theme]
        style = f'''
  text {{ font-family: {SANS}; }}
  .surface {{ fill: {c['surface']}; stroke: {c['border']}; stroke-width: 1; }}
  .node {{ fill: {c['node']}; stroke: {c['nstroke']}; stroke-width: 1.25; }}
  .acc {{ fill: {c['abg']}; stroke: {c['accent']}; }}
  .dash {{ stroke-dasharray: 5 4; }}
  .none {{ fill: none; }}
  .t {{ fill: {c['text']}; font-size: 13.5px; font-weight: 600; }}
  .s {{ fill: {c['sec']}; font-size: 12px; }}
  .p {{ fill: {c['text']}; font-size: 12px; }}
  .m {{ fill: {c['text']}; font-size: 12px; font-family: {MONO}; }}
  .c {{ font-family: {MONO}; font-size: 11.5px; }}
  .h {{ fill: {c['sec']}; font-size: 10.5px; font-weight: 600; letter-spacing: 0.07em; }}
  .edge {{ fill: none; stroke: {c['edge']}; stroke-width: 1.5; }}
  .ah {{ fill: {c['edge']}; }}
  .line {{ stroke: {c['edge']}; stroke-width: 1.25; fill: none; }}
  .grid {{ stroke: {c['grid']}; stroke-width: 1; fill: none; }}
  .afill {{ fill: {c['accent']}; }}
  .asoft {{ fill: {c['abg']}; stroke: {c['accent']}; stroke-width: 1.25; }}
  .astroke {{ stroke: {c['accent']}; stroke-width: 2; fill: none; }}
  .mark {{ stroke: {c['text']}; stroke-width: 2; fill: none; }}
  .markf {{ fill: {c['text']}; }}
  .k1 {{ stroke: {c['accent']}; stroke-width: 2; fill: none; }}
  .k2 {{ stroke: {c['s2']}; stroke-width: 2; fill: none; stroke-dasharray: 7 4; }}
  .k3 {{ stroke: {c['s3']}; stroke-width: 2; fill: none; stroke-dasharray: 2 4; stroke-linecap: round; }}
'''
        body = '\n'.join(self.items)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" aria-label="{esc(self.label)}">\n'
                f'<title>{esc(self.label)}</title>\n<style>{style}</style>\n'
                '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
                'markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>\n'
                f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="10" class="surface"/>\n'
                f'{body}\n</svg>\n')


def signal_path():
    g = Svg(800, 424, 'The path of a sound from its audio source to the output device')
    g.text(20, 28, 'AUDIO SOURCES', 'h')
    g.text(225, 28, 'VOICES', 'h')
    g.text(430, 28, 'MIXING BUS (OPTIONAL)', 'h')
    g.text(630, 28, 'ENGINE', 'h')

    g.box(20, 75, 165, 62, [('m', 'AudioSource'), ('s', 'a sound effect')])
    g.box(20, 237, 165, 62, [('m', 'AudioSource'), ('s', 'the music')])

    g.box(225, 44, 170, 58, [('t', 'Voice'), ('s', 'sound filters, volume, pan')])
    g.box(225, 112, 170, 58, [('t', 'Voice'), ('s', 'sound filters, volume, pan')])
    g.box(225, 239, 170, 58, [('t', 'Voice'), ('s', 'sound filters, volume, pan')])
    g.text(310, 194, 'each `play()` starts a voice', 's', 'middle')
    g.text(310, 211, 'and returns its `SoundHandle`', 's', 'middle')

    g.edge(185, 106, 225, 73)
    g.edge(185, 106, 225, 141)
    g.edge(185, 268, 225, 268)

    g.box(430, 78, 165, 58, [('t', 'Bus'), ('s', 'bus filters, volume')])
    g.edge(395, 73, 430, 98)
    g.edge(395, 141, 430, 116)

    g.box(630, 146, 150, 92, [('t', 'Engine'), ('m', 'SoLoud.instance'), ('s', 'mix, global filters,'), ('s', 'global volume')])
    g.edge(595, 107, 630, 176)
    g.edge(395, 268, 630, 208)

    g.box(630, 296, 150, 46, [('t', 'Output device')], accent=True)
    g.edge(705, 238, 705, 296, curve=False)

    g.box(430, 300, 165, 46, [('t', 'Visualization'), ('s', 'wave and FFT data')], dashed=True)
    g.box(430, 358, 165, 46, [('t', 'Output capture'), ('s', 'the mix as a stream')], dashed=True)
    g.add('<path d="M630 226H618Q612 226 612 232V317Q612 323 606 323H597" class="edge dash" marker-end="url(#ah)"/>')
    g.add('<path d="M612 323V375Q612 381 606 381H597" class="edge dash" marker-end="url(#ah)"/>')
    return g


def filter_chain():
    g = Svg(800, 326, 'The order of the filters in a scope and the order of the scopes')
    g.text(20, 28, 'ONE SCOPE: THE FILTERS RUN IN THE ORDER OF THEIR INDEX', 'h')
    y = 48
    names = ['parametricEqFilter', 'echoFilter', 'limiterFilter']
    xs = [110, 320, 530]
    for i, (x, n) in enumerate(zip(xs, names)):
        g.box(x, y, 180, 56, [('m', n), ('s', f'index {i}')])
    g.text(20, y + 32, 'audio in', 's')
    g.edge(74, y + 28, 110, y + 28, curve=False)
    g.edge(290, y + 28, 320, y + 28, curve=False)
    g.edge(500, y + 28, 530, y + 28, curve=False)
    g.edge(710, y + 28, 746, y + 28, curve=False)
    g.text(752, y + 32, 'out', 's')
    notes = [('`activate(index: 0)`', 'puts a filter first'), ('`moveTo(i)`', 'moves an active filter'),
             ('`activate()`', 'adds a filter last')]
    for x, (code, what) in zip(xs, notes):
        g.text(x + 90, y + 78, code, 's', 'middle')
        g.text(x + 90, y + 95, what, 's', 'middle')

    g.add(f'<path d="M20 172H780" class="grid"/>')
    g.text(20, 204, 'ALONG THE PATH OF A SOUND: ONE SCOPE AFTER THE OTHER', 'h')
    y = 224
    scopes = [('Sound filters', 'sound.filters'), ('Bus filters', 'bus.filters'),
              ('Global filters', 'SoLoud.instance.filters')]
    for x, (t, m) in zip(xs, scopes):
        g.box(x, y, 180, 56, [('t', t), ('m', m)])
    g.text(20, y + 32, 'a voice', 's')
    g.edge(74, y + 28, 110, y + 28, curve=False)
    g.edge(290, y + 28, 320, y + 28, curve=False)
    g.edge(500, y + 28, 530, y + 28, curve=False)
    g.edge(710, y + 28, 746, y + 28, curve=False)
    g.text(752, y + 32, 'out', 's')
    g.text(410, y + 80, 'each scope holds up to 8 active filters', 's', 'middle')
    return g


def stream_buffers():
    g = Svg(800, 404, 'What a push buffer stream in preserved mode, one in released mode and a pull buffer stream keep in memory')
    x0, x1 = 230, 770
    w = x1 - x0

    def px(f):
        return round(x0 + w * f, 1)

    def row(y, title, code, note, filled, freed=None, play=0.36, more=None):
        g.text(20, y + 10, title, 't')
        g.text(20, y + 28, code[0], 'm')
        if len(code) > 1:
            g.text(20, y + 44, code[1], 'm')
        g.add(f'<rect x="{x0}" y="{y}" width="{w}" height="28" rx="5" class="node dash"/>')
        if freed:
            a, b = freed
            g.add(f'<rect x="{px(a)}" y="{y}" width="{round(w * (b - a), 1)}" height="28" rx="5" class="node"/>')
            g.text(round((px(a) + px(b)) / 2, 1), y + 18, 'freed', 's', 'middle')
        a, b = filled
        g.add(f'<rect x="{px(a)}" y="{y}" width="{round(w * (b - a), 1)}" height="28" rx="5" class="asoft"/>')
        xp = px(play)
        g.add(f'<path d="M{xp} {y - 7}V{y + 35}" class="mark"/>')
        g.add(f'<path d="M{xp - 5} {y - 13}H{xp + 5}L{xp} {y - 6}z" class="markf"/>')
        if more:
            xm = px(filled[1])
            g.edge(xm + 78, y + 14, xm + 6, y + 14, curve=False)
            g.text(xm + 84, y + 18, more, 's')
        g.text(x0, y + 54, note, 's')

    g.text(x0, 28, 'START OF THE AUDIO', 'h')
    g.text(x1, 28, 'END', 'h', 'end')
    row(62, 'Push buffer', ['BufferingType', '  .preserved'],
        'Everything received stays in memory: seek, loop and several voices work.',
        (0, 0.62))
    row(170, 'Push buffer', ['BufferingType', '  .released'],
        'The data already played is freed. The position always reads 0.',
        (0.36, 0.62), freed=(0, 0.36))
    row(278, 'Pull buffer', ['setPullBufferStream'],
        'A fixed window of decoded data moves with the play position.',
        (0.345, 0.5), more='`onMoreDataIsNeeded`')

    y = 372
    g.add(f'<rect x="{x0}" y="{y}" width="26" height="14" rx="3" class="asoft"/>')
    g.text(x0 + 34, y + 11, 'in memory', 's')
    g.add(f'<rect x="{x0 + 120}" y="{y}" width="26" height="14" rx="3" class="node dash"/>')
    g.text(x0 + 154, y + 11, 'not received or not kept', 's')
    xp = x0 + 330
    g.add(f'<path d="M{xp} {y - 2}V{y + 16}" class="mark"/>')
    g.text(xp + 10, y + 11, 'play position', 's')
    return g


def listener_3d():
    g = Svg(800, 372, 'The listener, a sound source and the minimum and maximum distance of the source')
    sx, sy = 566, 168          # source
    lx, ly = 404, 252          # listener
    g.add('<defs><clipPath id="clip"><rect x="1" y="1" width="798" height="370" rx="10"/></clipPath></defs>')
    g.add(f'<g clip-path="url(#clip)"><circle cx="{sx}" cy="{sy}" r="262" class="line dash"/>'
          f'<circle cx="{sx}" cy="{sy}" r="62" class="asoft"/></g>')

    # distance
    g.add(f'<path d="M{lx + 13} {ly - 7}L{sx - 9} {sy + 5}" class="line dash"/>')
    g.text(468, 197, 'distance', 's', 'middle')

    # source and its velocity
    g.add(f'<circle cx="{sx}" cy="{sy}" r="7" class="afill"/>')
    g.edge(sx + 9, sy, sx + 50, sy, curve=False)
    g.text(sx + 30, sy - 9, 'velocity', 's', 'middle')
    g.text(sx, sy + 84, 'Source', 't', 'middle')
    g.text(sx, sy + 101, 'a voice from `play3d`', 's', 'middle')

    # listener, at and up
    g.add(f'<circle cx="{lx}" cy="{ly}" r="13" class="node"/>')
    g.add(f'<circle cx="{lx}" cy="{ly}" r="3.5" class="markf"/>')
    g.edge(lx, ly - 14, lx, ly - 60, curve=False)
    g.text(lx - 8, ly - 50, 'up', 's', 'end')
    g.edge(lx - 13, ly + 5, lx - 56, ly + 22, curve=False)
    g.text(lx - 32, ly + 34, 'at', 's', 'middle')
    g.text(lx + 2, ly + 36, 'Listener', 't')
    g.text(lx + 2, ly + 53, 'position, at, up, velocity', 's')

    # the two distances
    g.text(sx, sy - 88, 'minimum distance', 'p', 'middle')
    g.text(sx, sy - 71, 'full volume inside', 's', 'middle')
    g.text(346, 52, 'maximum distance', 'p')
    g.text(346, 69, 'no quieter beyond', 's')
    g.text(672, 316, 'between the two, the volume', 's', 'middle')
    g.text(672, 333, 'follows the attenuation model', 's', 'middle')

    # axes
    ox, oy = 76, 300
    g.text(20, oy - 92, 'RIGHT-HANDED COORDINATES', 'h')
    g.edge(ox, oy, ox + 62, oy, curve=False)
    g.edge(ox, oy, ox, oy - 62, curve=False)
    g.edge(ox, oy, ox - 38, oy + 38, curve=False)
    g.text(ox + 68, oy + 4, 'X', 't')
    g.text(ox + 12, oy - 58, 'Y', 't')
    g.text(ox - 44, oy + 56, 'Z', 't', 'middle')
    return g


def attenuation_3d():
    g = Svg(800, 356, 'The volume of a 3D source against its distance for the inverse, linear and exponential attenuation models')
    px0, px1, py0, py1 = 78, 760, 54, 282
    dmax, mn, mx = 12.0, 1.0, 10.0

    def X(d):
        return round(px0 + (px1 - px0) * d / dmax, 2)

    def Y(v):
        return round(py1 - (py1 - py0) * v, 2)

    def clampd(d):
        return min(max(d, mn), mx)

    models = [
        ('k1', lambda d: mn / (mn + 1 * (clampd(d) - mn)), 'inverse, rolloff 1'),
        ('k2', lambda d: 1 - 1 * (clampd(d) - mn) / (mx - mn), 'linear, rolloff 1'),
        ('k3', lambda d: math.pow(clampd(d) / mn, -2), 'exponential, rolloff 2'),
    ]
    for v in (0.5, 1.0):
        g.add(f'<path d="M{px0} {Y(v)}H{px1}" class="grid"/>')
    for d, label in ((mn, 'minimum distance'), (mx, 'maximum distance')):
        g.add(f'<path d="M{X(d)} {py0 - 14}V{py1}" class="line dash"/>')
        g.text(X(d) + 6 if d == mn else X(d) - 6, py0 - 20, label, 's', 'start' if d == mn else 'end')
    g.add(f'<path d="M{px0} {py0 - 14}V{py1}H{px1}" class="line"/>')
    for v in (0, 0.5, 1):
        g.text(px0 - 10, Y(v) + 4, f'{v:g}', 's', 'end')
    for d in range(0, 13, 2):
        g.add(f'<path d="M{X(d)} {py1}v5" class="line"/>')
        g.text(X(d), py1 + 20, str(d), 's', 'middle')
    g.text((px0 + px1) / 2, py1 + 44, 'distance between the source and the listener', 's', 'middle')
    g.text(20, 30, 'VOLUME', 'h')

    for cls, fn, _ in models:
        pts = [(X(i / 20), Y(fn(i / 20))) for i in range(0, int(dmax * 20) + 1)]
        g.add('<path d="M' + 'L'.join(f'{x} {y}' for x, y in pts) + f'" class="{cls}"/>')

    lx, ly = 392, 84
    g.add(f'<rect x="{lx - 14}" y="{ly - 20}" width="210" height="76" rx="8" class="node"/>')
    for i, (cls, _, label) in enumerate(models):
        y = ly + i * 20
        g.add(f'<path d="M{lx} {y}h34" class="{cls}"/>')
        g.text(lx + 44, y + 4, label, 'p')
    return g


def xiph_build_modes():
    g = Svg(800, 392, 'How hook/build.dart chooses where the Xiph libraries come from')
    g.box(20, 20, 170, 40, [('m', 'hook/build.dart')])
    rows = [
        (92, 'no_xiph_libs: true?', 'Without Xiph libs', 'reduced binary size, no Ogg/Opus/FLAC'),
        (168, '<platform>_use_system_libs: true?', 'System libraries', 'links system apt, brew, pacman, vcpkg'),
        (244, '<platform>_force_build_libs: true?', 'Build from source', 'Git clone + CMake build into .dart_tool'),
    ]
    prev = 60
    for y, q, t, s in rows:
        g.edge(105, prev, 105, y, curve=False, label='no' if prev != 60 else None,
               lpos=(122, (prev + y) / 2 + 4))
        g.box(20, y, 300, 46, [('m', q)], rx=23)
        g.edge(320, y + 23, 440, y + 23, curve=False, label='yes')
        g.box(440, y, 340, 46, [('t', t), ('s', s)])
        prev = y + 46
    g.edge(105, prev, 105, 320, curve=False, label='no', lpos=(122, (prev + 320) / 2 + 4))
    g.box(20, 320, 300, 52, [('t', 'Default: remote prebuilt libraries'),
                              ('s', 'downloaded on demand from GitHub releases')], accent=True)
    return g


DIAGRAMS = {
    'signal_path': signal_path,
    'filter_chain': filter_chain,
    'stream_buffers': stream_buffers,
    '3d_listener': listener_3d,
    '3d_attenuation': attenuation_3d,
    'xiph_build_modes': xiph_build_modes,
}

OUT.mkdir(parents=True, exist_ok=True)
for name in (sys.argv[1:] or DIAGRAMS):
    g = DIAGRAMS[name]()
    for theme in THEMES:
        (OUT / f'{name}.{theme}.svg').write_text(g.render(theme))
    print('wrote', name)
