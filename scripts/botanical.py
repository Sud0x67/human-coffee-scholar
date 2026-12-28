"""Botanical plates for the coffee cherry, in a shared 560-unit view box."""
from math import cos, sin
from html import escape


def label(left, top, title, english, anchor="middle"):
    return (f'<text x="{left}" y="{top}" text-anchor="{anchor}" font-size="21">{title}</text>'
            f'<text x="{left}" y="{top+20}" text-anchor="{anchor}" font-size="17" '
            f'font-family="Georgia,serif" font-style="italic" fill="#78422e">{english}</text>')


def leader(left, top, stop, level, region):
    return (f'<g data-target="{region}" fill="#382d20" stroke="#fff9e5" stroke-width="1.2">'
            f'<path d="M{left} {top}L{stop} {level}" stroke-width="3.2"/>'
            f'<path d="M{left} {top}L{stop} {level}" stroke="#382d20" stroke-width="1.45"/>'
            f'<circle cx="{left}" cy="{top}" r="3.5"/></g>')


def plate(name, number, height, content, caption, chapter=4):
    palette = {
        'skin': ('#ffb584', '#c6422a', '#6d1b16'),
        'pulp': ('#ffeeb9', '#efb65e', '#c07939'),
        'gel': ('#fffad5', '#f4de98', '#d7b766'),
        'shell': ('#ffefb9', '#cd984d', '#885328'),
        'film': ('#fffef1', '#f3ebcc', '#c8bea2'),
        'seed': ('#e6e8b6', '#bdc889', '#849359'),
        'green': ('#d8deac', '#96a26e', '#475b3e'),
        'stem': ('#b3ad60', '#798142', '#393f28')
    }
    gradients = ''.join(
        f'<linearGradient id="{name}-{key}" x1="5%" y1="15%" x2="93%" y2="71%">'
        f'<stop stop-color="{light}"/><stop offset=".55" stop-color="{mid}"/>'
        f'<stop offset="1" stop-color="{dark}"/></linearGradient>'
        for key, (light, mid, dark) in palette.items())
    pattern = f"""<pattern id="{name}-grain" width="13" height="11" patternUnits="userSpaceOnUse">
        <path d="M1 4l2 -1M6 9l3 -2M10 4l1 -1" stroke="#402f1d" stroke-width=".8" opacity=".37"/>
        <path d="M3 7l1 -1M7 3l2 -2" stroke="#fffddd" opacity=".72"/></pattern>"""
    artwork = content.replace('url(#', f'url(#{name}-')
    return (f'<figure class="botany"><svg viewBox="0 0 560 {height}" role="img" '
            f'aria-label="{escape(caption)}" fill="#163c30"><defs>{gradients}{pattern}</defs>'
            f'<rect width="560" height="{height}" fill="#f6efdd"/>{artwork}</svg>'
            f'<figcaption>图 {chapter}·{number}　{caption}</figcaption></figure>')


def surface(shape, fill, region, outline='#624728'):
    return (f'<{shape} data-region="{region}" fill="url(#{fill})" stroke="{outline}" stroke-width="1.25"/>'
            f'<{shape} fill="url(#grain)" pointer-events="none"/>')


def embryo():
    return ('<path data-region="embryo" d="M52 89 Q43 80 41 69 C29 69 23 51 25 46 '
            'Q38 47 41 62 Q38 47 46 43 Q55 61 46 69 Q47 78 54 86 Z" '
            'fill="#fff0b2" stroke="#65492b" stroke-width="1.6"/>'
            '<path d="M42 68L30 52M44 68L46 51" fill="none" stroke="#ad804b"/>')


def stalk():
    return ('<path data-region="stalk" d="M-20 0Q-3 5 -9 37L5 40 Q1 13 20 0L0 -9Z" '
            'fill="url(#stem)" stroke="#433822" stroke-width="2"/>'
            '<path d="M-4 36Q0 12 -3 3M2 34Q1 12 7 1" stroke="#454622" fill="none"/>')


def scar():
    return ('<path data-region="scar" d="M-19 4L-12 -4L-4 0L1 -6L9 0L15 -3L20 5Q0 12 -19 4Z" '
            'fill="#71412a" stroke="#512816"/><ellipse cy="2" rx="11" ry="3" fill="#cd8350"/>')


def specimen(kind, left, top, scale, angle=0, breadth=1):
    cherry = kind == 'skin'
    radius = 69 if cherry else 53
    body = surface(f'ellipse rx="{radius}" ry="79"', kind, kind)
    if cherry:
        body += f'<g transform="translate(0 -78)">{scar()}</g><g transform="translate(0 76)">{stalk()}</g>'
        body += '<path d="M-51 -25Q-46 -52 -19 -61Q-37 -47 -43 -25Z" fill="#fff0bb" opacity=".62"/>'
    elif kind in ('green', 'film'):
        body += ('<path d="M-2 -78 C-18 -32 13 0 -2 37 Q-7 60 3 78 Q2 47 8 32 '
                 'C20 -13 -9 -32 -2 -78" fill="#624427" stroke="#5a4627" stroke-width="1.3"/>'
                 '<path d="M0 -67C-12 -36 15 1 2 38L0 57" fill="none" stroke="#fbe5af" stroke-width="3"/>')
    strokes = []
    for step in range(1, 24):
        offset = radius * sin(step * .062)
        for side in (-1, 1):
            extent = 74 if side == 1 else 55
            points = ' '.join(f'{side*offset*cos(level):.1f},{77*sin(level):.1f}'
                              for level in [index/12 for index in range(-extent//5 + (step%4), 18)])
            strokes.append(f'<polyline points="{points}"/>')
    return (f'<g transform="translate({left} {top}) rotate({angle}) scale({scale*breadth} {scale})">'
            f'{body}<g stroke="#402716" stroke-width=".8" opacity=".36" fill="none">{"".join(strokes)}</g></g>')


def fruit():
    center, middle = 184, 212
    layers = [('skin', 0, 167, 175), ('pulp', 0, 155, 163),
              ('gel', 3, 137, 149), ('shell', 7, 120, 134),
              ('film', 11, 108, 121), ('seed', 15, 95, 110)]
    drawing = f'<g transform="translate({center} {middle})">'
    for key, offset, width, height in layers:
        if not offset:
            drawing += surface(f'ellipse rx="{width}" ry="{height}"', key, key)
        else:
            shape = f'path d="M{offset} -{height}a{width} {height} 0 0 1 0 {height*2}Z"'
            for flip in (1, -1):
                drawing += f'<g transform="scale({flip} 1)">{surface(shape, key, key)}</g>'
    for flip in (1, -1):
        drawing += f'<g transform="scale({flip} 1) translate(15 0)">{embryo()}</g>'
    drawing += f'<g transform="translate(0 -174)">{scar()}</g><g transform="translate(0 172)">{stalk()}</g></g>'
    drawing += label(18, 28, '花端', 'Blossom end', 'start') + leader(176, 40, 89, 26, 'scar')
    drawing += label(35, 410, '果柄', 'Stalk', 'start') + leader(183, 404, 91, 404, 'stalk')
    names = [('外果皮', 'Exocarp'), ('果肉', 'Pulp'), ('黏液层', 'Mucilage'),
             ('内果皮', 'Parchment'), ('银皮', 'Silverskin'), ('胚乳', 'Endosperm')]
    for index, (title, english) in enumerate(names):
        level = 43 + index*57
        if index < 5:
            angle = [-.91, -.59, -.31, .025, .32][index]
            outer, inner = layers[index:index+2]
            left = center + sum(item[1]+item[2]*cos(angle) for item in (outer, inner))/2
            top = middle + (outer[3]+inner[3])*sin(angle)/2
        else:
            left, top = 263, 262
        drawing += leader(round(left, 2), round(top, 2), 385, level, layers[index][0])
        drawing += label(396, level, title, english, 'start')
    drawing += leader(242, 284, 385, 383, 'embryo') + label(396, 383, '胚', 'Embryo', 'start')
    return plate('fruit', 1, 450, drawing, '双籽咖啡果纵剖。花端在上，果柄在下；薄层放大，胚的位置以透视方式示出。')

def layers():
    drawing = specimen('skin', 94, 95, .79, -13)
    for left, fill in [(280, 'gel'), (466, 'shell')]:
        drawing += specimen(fill, left-26, 111, .69, -12) + specimen(fill, left+26, 117, .69, 14)
    drawing += ('<path d="M225 116Q219 85 238 70M298 76Q318 66 331 94" '
                'fill="none" stroke="#fffdf1" stroke-width="4" stroke-linecap="round"/>')
    drawing += specimen('film', 94, 358, .85, -10)
    drawing += specimen('green', 280, 358, .85, 9)
    drawing += '<g transform="translate(423 358) scale(.67)">'
    drawing += surface('path d="M0 -110A95 110 0 0 1 0 110Z"', 'seed', 'seed')
    drawing += embryo() + '</g>'
    drawing += leader(452, 406, 502, 394, 'embryo') + '<text x="506" y="400" font-size="21">胚</text>'
    stages = [('完整果实', 'Cherry'), ('去皮后带黏液', 'Mucilage'), ('带壳豆', 'Parchment'),
              ('银皮包裹种子', 'Silverskin'), ('露出种子表面', 'Green bean'), ('剖开看胚乳', 'Endosperm')]
    for index, (title, english) in enumerate(stages):
        row, column = divmod(index, 3)
        drawing += label(94+column*186, 215+row*242, title, english)
    drawing += '<path d="M20 260H540" stroke="#ad905c" stroke-dasharray="3 4"/>'
    return plate('layers', 2, 497, drawing, '上排从整果剥到带壳豆，下排取一粒剥去硬壳，再揭开银皮。图示各层的位置，不是加工顺序。')


def cross_seed(round_bean=False):
    rim = ('M-5 -51C-91 -62 -77 62 0 62C77 62 91 -62 5 -51' if round_bean else
           'M-5 -38Q-64 -42 -78 -31C-87 81 87 81 78 -31Q64 -42 5 -38')
    fold = ('C0 -17 35 8 12 25C-12 43 -39 14 -19 -3Q-6 -12 0 4'
            'Q-8 -4 -15 3C-28 18 -7 32 7 19C22 6 -8 -14 -5')
    start = -51 if round_bean else -38
    drawing = surface(f'path d="{rim} {fold} {start}Z"', 'seed', 'section', '#526340')
    drawing += f'<path data-region="crease" d="M5 {start} {fold} {start}" fill="#f3e5bd" stroke="#655435" stroke-width="1.4"/>'
    return drawing


def bean():
    drawing = specimen('green', 100, 144, 1.08)
    drawing += ('<path d="M24 143H174" stroke="#fff7d5" stroke-width="4"/>'
                '<path d="M24 143H174" stroke="#673022" stroke-dasharray="7 4" stroke-width="2"/>'
                '<text x="16" y="134" font-size="19">A</text><text x="169" y="134" font-size="19">A′</text>')
    drawing += label(100, 256, '平面看纵沟', 'Ventral view')
    drawing += f'<g transform="translate(364 147) scale(1.45)">{cross_seed()}</g>'
    drawing += label(364, 256, 'A—A′ 横切', 'Transverse section')
    drawing += leader(364, 98, 420, 48, 'crease') + label(429, 42, '纵沟', 'Furrow', 'start')
    drawing += '<path d="M24 300H536" stroke="#b59d75"/>'
    drawing += '<g transform="translate(148 444)">'
    drawing += surface('path d="M0 -110A95 110 0 0 1 0 110Z"', 'seed', 'seed') + embryo() + '</g>'
    drawing += label(158, 588, '纵切示胚位', 'Longitudinal section')
    drawing += leader(213, 429, 119, 410, 'seed') + label(107, 405, '胚乳', 'Endosperm', 'end')
    drawing += leader(192, 515, 91, 505, 'embryo') + label(85, 501, '胚', 'Embryo', 'end')
    drawing += ('<g fill="none" stroke="#9a623b" stroke-dasharray="4 4">'
                '<ellipse cx="188" cy="511" rx="23" ry="30"/><path d="M188 481L297 367M188 541L297 524"/></g>')
    drawing += f'<g transform="translate(232 214) scale(3.7)">{embryo()}</g>'
    drawing += leader(404, 421, 451, 398, 'embryo') + label(491, 376, '子叶', 'Cotyledon')
    drawing += leader(419, 527, 460, 505, 'embryo') + label(502, 481, '胚根', 'Radicle')
    drawing += label(400, 588, '胚的放大图', 'Embryo')
    return plate('bean', 3, 626, drawing, '同一粒种子的平面、横切与纵切。横切可见向内折入的胚乳，纵切显示靠近凸面的胚。')


def peaberry():
    drawing = '<path d="M280 21V545" stroke="#bea782" stroke-dasharray="3 5"/>'
    for center, single in [(140, False), (420, True)]:
        drawing += label(center, 35, '单籽果' if single else '双籽果', 'One seed' if single else 'Two seeds')
        drawing += specimen('skin', center, 132, .72)
        drawing += f'<path d="M{center-70} 132h140" stroke="#fff0bb" stroke-width="3"/>'
        drawing += f'<path d="M{center-70} 132h140" stroke="#3c2d25" stroke-width="1.7" stroke-dasharray="5 4"/>'
        drawing += f'<g transform="translate({center} 310)">'
        drawing += surface('ellipse rx="95" ry="84"', 'skin', 'skin')
        drawing += surface('ellipse rx="88" ry="77"', 'pulp', 'pulp')
        if single:
            drawing += f'<g transform="rotate(90) scale(1.12)">{cross_seed(True)}</g>'
        else:
            for side in (-1, 1):
                drawing += f'<g transform="translate({side*32} 0) rotate({-side*90}) scale(.77)">{cross_seed()}</g>'
        drawing += '</g>'
        if single:
            drawing += specimen('green', center, 463, .64, 12, 1.24)
        else:
            for side in (-1, 1):
                drawing += specimen('green', center+side*42, 463, .68, side*14)
        drawing += label(center, 547, '圆豆' if single else '普通豆', 'Peaberry' if single else 'Flat beans')
    return plate('peaberry', 4, 589, drawing, '从上到下：整果、沿虚线横切、取出的种子。横切图简化了薄层；下排种子均朝向有沟的一面。')


BOTANICAL_PLATES = {'fruit': fruit, 'layers': layers, 'bean': bean, 'peaberry': peaberry}
