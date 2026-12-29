from html import escape
import json
from pathlib import Path

from botanical import BOTANICAL_PLATES
from atlas import BASES, origin_map, harvest_calendar
from processing import PROCESS_PLATES
from roasting import ROAST_PLATES
from brewing import BREW_PLATES
from pourover import POUR_PLATES
from espresso import ESPRESSO_PLATES
from immersion import IMMERSION_PLATES
from sensory import SENSORY_PLATES
from instant import INSTANT_PLATES
from caffeine import CAFFEINE_PLATES


def figure(content, caption, height=260):
    return f'<figure><svg viewBox="0 0 560 {height}" role="img" aria-label="{escape(caption)}" font-size="16" fill="#123e2e"><rect width="560" height="{height}" fill="#f4eddb"/>{content}</svg><figcaption>{caption}</figcaption></figure>'




def bars(rows, keys, title):
    ceiling = max(sum(values) for label, values in rows)
    colors = ['#763f2a', '#d88d49', '#518877']
    drawing = ''
    for index, key in enumerate(keys):
        drawing += f'<rect x="{25+index*170}" y="19" width="14" height="14" fill="{colors[index]}"/><text x="{47+index*170}" y="32">{key}</text>'
    for index, (label, values) in enumerate(rows):
        top = 58 + index*58
        drawing += f'<text x="20" y="{top+20}">{label}</text>'
        left = 128
        for position, value in enumerate(values):
            width = 398*value/ceiling
            drawing += f'<rect x="{left}" y="{top}" width="{width}" height="30" fill="{colors[position]}"/>'
            if width >= 38:
                ink = '#19261e' if position == 1 else 'white'
                drawing += f'<text x="{left+width/2}" y="{top+21}" fill="{ink}" text-anchor="middle">{value:g}</text>'
            left += width
    return figure(drawing, title, 56+len(rows)*58)


def lineage():
    drawing = '<g fill="none" stroke="#416151" stroke-width="3"><path d="M102 66V104H188V148 M364 66V104H230V148 M419 66V148 M209 202V243H300V291 M419 202V243H346V291"/></g>'
    for center, top, label in [(102, 39, '铁皮卡'), (392, 39, '波旁'), (209, 175, '新世界'), (419, 175, '卡杜拉'), (323, 318, '卡杜艾')]:
        drawing += f'<rect x="{center-80}" y="{top-27}" width="160" height="54" rx="9" fill="#d6dfc7"/><text x="{center}" y="{top+8}" text-anchor="middle" font-size="24">{label}</text>'
    drawing += '<g fill="#8a3d22" font-size="20"><text x="162" y="92">自然杂交</text><text x="433" y="113">自然突变</text><text x="275" y="231">人工杂交</text></g>'
    return figure(drawing, '从上向下读：新世界和卡杜拉是卡杜艾的两个亲本。图中省略了多代选育过程。', 362)


def internodes():
    drawing = ''
    for center, spacing in [(145, 51), (415, 30)]:
        drawing += f'<path d="M{center} 195V{179-3*spacing}" stroke="#80522e" stroke-width="6"/>'
        for level in range(4):
            height = 179 - level * spacing
            for direction in (1, -1):
                drawing += f'<g transform="translate({center} {height}) scale({direction} 1)"><path d="M6 0 Q37 -34 85 -16 Q50 10 6 0" fill="#657e4e"/><path d="M0 0L77 -15" stroke="#cecd94" stroke-width="2"/></g>'
        drawing += f'<path d="M{center+92} 179h12v-{spacing}h-12" fill="none" stroke="#9e3a20" stroke-width="3"/>'
    drawing += '<g font-size="22" text-anchor="middle"><text x="145" y="228">节间较长</text><text x="415" y="228">节间较短</text></g>'
    return figure(drawing, '两段主干各有四对叶，括号标出一个节间。为方便比较，把各对叶片画在同一平面上。', 248)


def arabica_range():
    west, north, scale = 31.5, 10.5, 560 / 12
    atlas_west, atlas_north, atlas_east, _, borders = BASES['africa']
    zoom = scale * (atlas_east - atlas_west) / 560
    drawing = '<svg width="560" height="420" overflow="hidden"><image href="arabica-relief.png" width="560" height="420"/>'
    drawing += f'<g transform="translate({(atlas_west-west)*scale} {(north-atlas_north)*scale}) scale({zoom})">'
    drawing += f'<path d="{borders}" stroke="#786043" fill="none" stroke-width=".45" stroke-dasharray="2 1"/>'
    drawing += f'<path d="{BASES["lakes"][-1]}" fill="#92bec2" stroke="#558980" stroke-width=".35"/></g>'
    drawing += '<g font-size="19" stroke="#f7efdc" stroke-width="4" stroke-linejoin="round" paint-order="stroke">'
    drawing += '<text x="23" y="148">南苏丹</text><text x="151" y="56">埃塞俄比亚高原</text><text x="260" y="343">肯尼亚</text>'
    drawing += '<text transform="translate(278 255) rotate(-62)" fill="#644827" letter-spacing="5">东非大裂谷</text>'
    drawing += '<text x="512" y="46">北</text><path d="M522 55v36" stroke="#123e2e" stroke-width="2"/><path d="M522 51l-6 16 6-4 6 4Z" stroke="none"/>'
    sites = [
        ('卡法森林', 36.056, 7.37, 0, -15, 'middle', False),
        ('哈雷纳森林', 39 + 44/60, 6 + 24/60, 12, 7, 'start', False),
        ('博马高原', 34 + 26/60, 6 + 6/60, -12, 6, 'end', False),
        ('马萨比特山', 37 + 58/60, 2 + 16/60, 13, 7, 'start', True),
    ]
    for name, longitude, latitude, dx, dy, anchor, disputed in sites:
        left, top = (longitude-west)*scale, (north-latitude)*scale
        drawing += f'<g transform="translate({left:.1f} {top:.1f})">'
        drawing += '<circle r="7" fill="#fffaf0" stroke="#953919" stroke-width="3"/>' if disputed else '<circle r="7" fill="#953919" stroke-width="2"/>'
        drawing += f'<text x="{dx}" y="{dy}" text-anchor="{anchor}" font-weight="bold">{name}</text></g>'
    drawing += '</g></svg><g font-size="18"><circle cx="26" cy="445" r="7" fill="#953919"/><text x="42" y="451">原生分布代表地点</text>'
    drawing += '<circle cx="285" cy="445" r="7" fill="#fffaf0" stroke="#953919" stroke-width="3"/><text x="301" y="451">是否原生尚有争议</text></g>'
    return figure(drawing, '地形：Mapzen Terrain Tiles；国界与湖泊：Natural Earth。', 469)


def history_map(region):
    regional = region == 'seas'
    west, north, span = (22, 26, 34) if regional else (-93, 64, 215)
    scale = 560 / span
    height = 379 if regional else 261
    def project(longitude, latitude):
        return round((longitude-west)*scale, 1), round((north-latitude)*scale, 1)

    land = json.loads((Path(__file__).resolve().parents[1] / 'data/coastlines.json').read_text())[region]
    drawing = f'<rect width="560" height="{height}" fill="#dce9e6"/>'
    for ring in land:
        points = ' '.join('%g,%g' % project(*point) for point in ring)
        drawing += f'<polygon points="{points}" fill="#e9dcb9" stroke="#a59e79" stroke-width=".7"/>'
    if regional:
        labels = [('博马高原',34.7,6.2,-85,0),('亚的斯亚贝巴',38.75,9,-105,-12),
                  ('摩卡港',43.25,13.32,12,-4),('吉达',39.17,21.49,-36,-10),
                  ('麦加',39.83,21.42,10,8),('亚丁',45.03,12.8,12,15)]
        drawing += '<g font-size="20"><text x="42" y="258">南苏丹</text><text x="258" y="342">埃塞俄比亚</text><text x="403" y="160">也门</text><text x="392" y="47">阿拉伯半岛</text><text x="426" y="262" fill="#326478">亚丁湾</text><text transform="translate(261 121) rotate(55)" fill="#326478">红 海</text></g>'
        caption = '红海周边的高原、城市与港口。博马高原的圆点只标示大致位置。底图：Natural Earth。'
    else:
        labels = [('阿姆斯特丹',4.9,52.37,10,-4),('巴黎',2.35,48.86,10,16),
                  ('苏里南',-55.2,5.85,-58,23),('卡宴',-52.33,4.93,11,6),
                  ('巴西北部',-48.5,-1.45,9,26),('牙买加',-77.3,18.1,-30,-13),
                  ('马提尼克',-61,14.6,10,-5),('也门',43.25,13.32,-38,-11),
                  ('马拉巴尔',75.8,11.25,-26,-14),('爪哇',106.85,-6.2,-19,28),
                  ('留尼汪',55.53,-21.13,9,10)]
        places = {name:project(longitude,latitude) for name,longitude,latitude,*offset in labels}
        routes = [('铁皮卡','也门 马拉巴尔 爪哇 阿姆斯特丹',284),
                  ('','阿姆斯特丹 苏里南 卡宴 巴西北部',308),
                  ('','阿姆斯特丹 巴黎 马提尼克 牙买加',332),
                  ('波旁','也门 留尼汪',361)]
        for family, route, baseline in routes:
            color = '#96391f' if family == '波旁' else '#12564d'
            points = ' '.join('%g,%g' % places[name] for name in route.split())
            drawing += f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="4 3"/>'
            drawing += f'<g fill="{color}"><text x="18" y="{baseline}">{family}</text><text x="96" y="{baseline}">{route.replace(" ", " → ")}</text></g>'
        height = 378
        caption = '区域用代表点标示。虚线表示引种关系，不代表实际航线。资料：世界咖啡研究组织。底图：Natural Earth。'
    for name, longitude, latitude, dx, dy in labels:
        left, top = project(longitude, latitude)
        drawing += f'<circle cx="{left}" cy="{top}" r="4" fill="#953919" stroke="white"/><text x="{left+dx}" y="{top+dy}" stroke="#faf6eb" stroke-width="3" paint-order="stroke">{name}</text>'
    return figure(drawing, caption, height)


def culture_map():
    west, north, east, south, outline = BASES['world']
    scale = 560 / (east - west)
    height = round((north - south) * scale)
    places = [
        ('埃塞俄比亚', 38.75, 9.03, 304, 165),
        ('阿拉伯咖啡', 54.38, 24.45, 389, 132),
        ('土耳其', 28.98, 41.01, 356, 56),
        ('维也纳', 16.37, 48.21, 318, 26),
        ('巴黎', 2.35, 48.86, 238, 49),
        ('米兰', 9.19, 45.46, 255, 99),
        ('瑞典', 18.07, 59.33, 274, 18),
        ('巴西', -46.63, -23.55, 161, 209),
        ('美国', -90.07, 29.95, 88, 104),
        ('日本喫茶店', 136.91, 35.18, 532, 61),
        ('越南', 105.85, 21.03, 407, 83),
        ('南洋咖啡店', 103.82, 1.35, 413, 175),
        ('香港鸳鸯', 114.17, 22.32, 494, 142),
        ('中国内地', 121.47, 31.23, 455, 48),
        ('澳白', 144.96, -37.81, 515, 242),
    ]
    drawing = f'<rect width="560" height="{height}" fill="#d9e6df"/><path d="{outline}" fill="#f6efdd" stroke="#948969" stroke-width=".8"/>'
    links = []
    for index, (place, longitude, latitude, left, top) in enumerate(places, 1):
        point = (longitude - west) * scale
        level = (north - latitude) * scale
        drawing += f'<path d="M{point} {level}L{left} {top}" stroke="#663922" stroke-width="1.5"/>'
        drawing += f'<circle cx="{point}" cy="{level}" r="3" fill="#a44225" stroke="white"/>'
        drawing += f'<circle cx="{left}" cy="{top}" r="14" fill="#21574c"/><text x="{left}" y="{top+6}" font-size="18" fill="white" text-anchor="middle">{index}</text>'
        links.append(f'<a href="#chapter2-{index}">{index:02}　{place}</a>')
    caption = '红点标出各节的代表地点，编号对应下方目录。底图：Natural Earth。'
    return figure(drawing, caption, height) + '<div class="culture-key">' + ''.join(links) + '</div>'


def kopi_guide():
    menu = [('Kopi', '甜炼乳', '炼乳含糖'), ('Kopi O', '不加奶', '加糖'),
            ('Kopi O Kosong', '不加奶', '不加糖'), ('Kopi C', '淡奶', '加糖'),
            ('Kopi C Kosong', '淡奶', '不加糖')]
    drawing = '<g font-size="18" text-anchor="middle">'
    for left, title in [(172, '点单用语'), (350, '奶'), (478, '糖')]:
        drawing += f'<text x="{left}" y="30">{title}</text>'
    for index, (order, milk, sugar) in enumerate(menu):
        top = 65 + index * 52
        color = {'甜炼乳': '#ae7043', '淡奶': '#916039', '不加奶': '#462c20'}[milk]
        drawing += f'<g transform="translate(0 {top})"><path d="M18 -24H542" stroke="#c8b89b"/>'
        drawing += '<path d="M61 -7q26 -5 0 17M25 -8q0 26 19 26t19 -26Z" fill="#fffaf0" stroke="#35685b" stroke-width="2"/>'
        drawing += f'<ellipse cx="44" cy="-8" rx="19" ry="5" fill="{color}"/>'
        drawing += f'<text x="90" y="7" text-anchor="start" font-size="20">{order}</text>'
        drawing += f'<text x="350" y="7">{milk}</text><text x="478" y="7">{sugar}</text></g>'
    return figure(drawing + '</g>', '新加坡常见的五种点法。「不加糖」指调制时不另加糖。杯中颜色仅作示意。资料：新加坡旅游局。', 305)


def early_drinks():
    drawing = '<g transform="translate(85 116)" stroke="#744325" stroke-width="1.5">'
    drawing += '<ellipse rx="65" ry="72" fill="#a0412a"/><ellipse rx="58" ry="65" fill="#e9ab63"/>'
    for side in (-1, 1):
        drawing += f'<g transform="scale({side} 1)">'
        for offset, width, height, color in [(3, 47, 56, '#f5d899'), (6, 40, 51, '#d5b16e'), (9, 34, 46, '#b0bb84')]:
            drawing += f'<path d="M{offset} -{height}a{width} {height} 0 0 1 0 {2*height}Z" fill="{color}"/>'
        drawing += '</g>'
    drawing += '</g><text x="85" y="218" text-anchor="middle">咖啡果纵剖</text>'
    for start, level, name, method, color in [
        ('126 67', 51, '干果皮', '加水煮', '#a0412a'),
        ('113 136', 165, '咖啡豆', '略烘后加水煮', '#673d27')
    ]:
        drawing += f'<g transform="translate(0 {level})">'
        drawing += f'<text x="224" y="7" text-anchor="middle" font-size="20">{name}</text>'
        drawing += f'<text x="366" y="7" text-anchor="middle" font-size="19">{method}</text>'
        drawing += '<path d="M265 0h31m138 0h26m-7 -5 7 5-7 5" fill="none" stroke="#826548" stroke-width="2"/>'
        drawing += '<path d="M479 0Q481 29 503 29T527 0" fill="#fffaf0" stroke="#744325" stroke-width="2"/>'
        drawing += f'<ellipse cx="503" rx="24" ry="6" fill="{color}"/></g>'
        left, top = start.split()
        drawing += f'<path d="M{left} {top}L166 {level}H186" stroke="#744325" stroke-width="2" fill="none"/>'
        drawing += f'<circle cx="{left}" cy="{top}" r="4" fill="#744325" stroke="white"/>'
    return figure(drawing, '阿尔皮诺在埃及记录的两种煮法：干果皮加水煮，或把咖啡豆略烘后再煮。果实薄层放大，杯中颜色仅作示意。', 237)


def brazil_share():
    drawing = '<g font-size="18"><rect x="148" y="15" width="16" height="16" fill="#246557"/><text x="172" y="30">巴西</text>'
    drawing += '<rect x="301" y="15" width="16" height="16" fill="#dfb576"/><text x="325" y="30">其他产地合计</text>'
    for index, (period, share) in enumerate([('1850 年', 50), ('19 世纪末五年', 70)]):
        top = 52 + index * 60
        drawing += f'<text x="132" y="{top+26}" text-anchor="end">{period}</text>'
        left = 148
        for amount, color, ink in [(share, '#246557', 'white'), (100-share, '#dfb576', '#462e1f')]:
            width = amount * 3.9
            drawing += f'<rect x="{left}" y="{top}" width="{width}" height="40" fill="{color}"/>'
            drawing += f'<text x="{left+width/2}" y="{top+27}" text-anchor="middle" fill="{ink}">{amount}%</text>'
            left += width
    return figure(drawing + '</g>', '巴西占世界咖啡产量的份额（约数）。每条横柱代表相应时期的世界总产量。资料：克莱因、卢纳，Feeding the World，第 7–8 页。', 173)


def introductions():
    events = [('1696、1699','印度马拉巴尔海岸 → 爪哇'),('1706','爪哇 → 阿姆斯特丹植物园'),
              ('1708','也门 → 波旁岛，初次引种失败'),('1714','阿姆斯特丹 → 巴黎'),
              ('1715、1718','也门 → 波旁岛，两批均有植株成活'),('1719','荷兰 → 苏里南'),
              ('1722','苏里南 → 卡宴'),('1723','巴黎 → 马提尼克'),
              ('1727','卡宴 → 巴西北部'),('1730','马提尼克 → 牙买加')]
    drawing = '<path d="M148 27V333" stroke="#bda37a" stroke-width="2"/>'
    for index, (year, event) in enumerate(events):
        top = 27+index*34
        color = '#96391f' if '波旁岛' in event else '#12564d'
        drawing += f'<g fill="{color}" font-size="18"><text x="126" y="{top+6}" text-anchor="end">{year}</text><circle cx="148" cy="{top}" r="5"/><text x="169" y="{top+6}">{event}</text></g>'
    return figure(drawing, '铁皮卡（绿）与波旁（赭）的引种记录。资料：世界咖啡研究组织。', 363)


def diagrams(key):
    if key in PROCESS_PLATES:
        return PROCESS_PLATES[key]()
    if key == 'culture_map':
        return culture_map()
    if key == 'kopi_guide':
        return kopi_guide()
    if key == 'early_drinks':
        return early_drinks()
    if key == 'brazil_share':
        return brazil_share()
    if key == 'arabica_range':
        return arabica_range()
    if key == 'redsea':
        return history_map('seas')
    if key == 'routes':
        return history_map('world')
    if key == 'dates':
        return introductions()
    if key == 'tea':
        return bars([('第一杯',[45,15]),('第二杯',[30,30]),('第三杯',[15,45])],['奶茶','黑咖啡'],'鸳鸯试配，每杯 60 克。')
    if key in BOTANICAL_PLATES:
        return BOTANICAL_PLATES[key]()
    if key == 'lineage':
        return lineage()
    if key == 'internodes':
        return internodes()
    if key in BREW_PLATES:
        return BREW_PLATES[key]()
    if key in IMMERSION_PLATES:
        return IMMERSION_PLATES[key]()
    if key in ESPRESSO_PLATES:
        return ESPRESSO_PLATES[key]()
    if key.startswith('atlas_'):
        return figure(*origin_map(key[6:]))
    if key == 'harvest':
        return figure(*harvest_calendar())
    if key in ROAST_PLATES:
        return ROAST_PLATES[key]()
    if key in POUR_PLATES:
        return POUR_PLATES[key]()
    if key in CAFFEINE_PLATES:
        return CAFFEINE_PLATES[key]()
    if key in INSTANT_PLATES:
        return INSTANT_PLATES[key]()
    if key in SENSORY_PLATES:
        return SENSORY_PLATES[key]()
    raise ValueError(key)
