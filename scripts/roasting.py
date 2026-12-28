import json
from pathlib import Path

from botanical import plate


PINE = '#234d3d'
RUST = '#994b29'
COLOURS = ['#87925d', '#d3ad5d', '#bb804c', '#aa6936', '#94512b', '#793f24', '#63301f', '#49271c', '#311c17']


def label(left, top, words, size=21, colour=PINE, anchor='middle'):
    return f'<text x="{left}" y="{top}" font-size="{size}" text-anchor="{anchor}" fill="{colour}">{words}</text>'


def stroke(path, colour=PINE, width=2, arrow=False):
    tip = ' marker-end="url(#tip)"' if arrow else ''
    return f'<path d="{path}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{tip}/>'


def box(left, top, width, height, fill='#fffaf0'):
    return f'<rect x="{left}" y="{top}" width="{width}" height="{height}" rx="9" stroke="#b8a682" fill="{fill}"/>'


def bean(left, top, tone, scale=1, angle=0, cut=False):
    group = f'<g transform="translate({left} {top}) rotate({angle}) scale({scale})">'
    shape = 'M-4 -51C48 -55 55 44 6 51C-44 58 -55 -42 -4 -51Z'
    group += f'<path d="{shape}" fill="{COLOURS[tone]}" stroke="#563821" stroke-width="1.8"/>'
    if cut:
        group += f'<path d="{shape}" transform="scale(.88)" fill="{COLOURS[max(0, tone-1)]}"/>'
        group += stroke('M-38 0Q-13 7 1 -4C29 -26 30 19 6 11Q-3 8 9 2', '#442516', 4)
    else:
        group += '<path d="M-4 -49C24 -12 -23 10 6 49C-6 23 27 -28 -4 -49" fill="#e3ba7e"/>'
        group += stroke('M-4 -49C24 -12 -23 10 6 49', '#422919', 3)
        group += '<path d="M-28 18Q-43 -18 -12 -39Q-31 -16 -28 18" fill="#fff4ce" opacity=".46"/>'
    return group + f'<path d="{shape}" fill="url(#grain)"/></g>'


def drawing(number, height, art, note):
    tip = ('<defs><marker id="tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
           '<path d="M0 0L6 3L0 6Z" fill="#994b29"/></marker></defs>')
    name = f'roast{number}'
    return plate(name, number, height, tip.replace('id="tip"', f'id="{name}-tip"') + art, note, chapter=7)


def roadmap():
    groups = [
        ('一　从生豆到熟豆', ['咖啡豆的烘焙过程', '烘焙机与热量的传递', '咖啡豆内部的变化']),
        ('二　烘焙与风味的科学', ['咖啡豆为什么变褐', '咖啡香气从哪里来', '酸、甜与苦的变化']),
        ('三　烘焙程度与新鲜度', ['读懂烘焙曲线', '咖啡烘焙度图鉴', '排气、养豆与储存'])]
    art = stroke('M87 144V707', '#aa895b', 3)
    for index, (title, topics) in enumerate(groups):
        top = 18 + 275*index
        art += label(277, top+31, title, 25)
        art += bean(87, top+148, index*3, .97, 12)
        art += stroke(f'M130 {top+148}h29m0 -66v132m0 0h28m-28 -66h28m-28 -66h28', '#aa895b')
        for offset, topic in enumerate(topics):
            number = 3*index + offset + 1
            row = top+54+66*offset
            art += (f'<a href="#chapter7-{number}" aria-label="7.{number} {topic}">'
                    + box(184, row, 350, 56, ['#fffaf0', '#e5eddf', '#f7e4c7'][index])
                    + label(228, row+36, f'7.{number}', 23, RUST)
                    + label(268, row+36, topic, 22, PINE, 'start') + '</a>')
    return ('<figure id="roast-map"><svg role="group" aria-label="第七章阅读导图" viewBox="0 0 560 835">'
            '<defs><pattern id="roastgrain" width="6" height="7" patternUnits="userSpaceOnUse">'
            '<path d="M1 2l2 -1" stroke="#412" opacity=".35"/></pattern></defs>'
            '<rect width="560" height="835" fill="#f6efdd"/>' + art.replace('#grain', '#roastgrain')
            + '</svg><figcaption>第七章阅读导图　从一锅豆子的变化，读到杯中的香气和滋味。</figcaption></figure>')


def stages():
    art = ''
    for index, (tone, name) in enumerate([(0, '生豆'), (1, '转黄'), (2, '转褐'), (4, '一爆前后'), (7, '继续深烘')]):
        left = 66 + index*107
        art += bean(left, 89, tone, .75+index*.073, 9)
        art += label(left, 184, name, 21)
    return drawing(1, 218, art, '烘焙中的颜色与体积变化示意。各阶段间隔不代表用时。')


def drum():
    art = ('<circle cx="180" cy="180" r="145" fill="#efe2c5" stroke="#715035" stroke-width="12"/>'
           '<circle cx="180" cy="180" r="129" stroke="#b29771" stroke-dasharray="3 6" fill="none"/>')
    for angle in (10, 100, 190, 280):
        art += f'<path d="M180 39l27 30" stroke="#715035" stroke-width="9" transform="rotate({angle} 180 180)"/>'
    for index, (left, top) in enumerate([(57,220),(70,244),(85,258),(103,272),(125,280),(147,299),(173,297),
                                         (191,309),(215,279),(86,232),(105,240),(122,253),(145,267),(170,271),(103,209),
                                         (94,172),(77,131),(104,115),(125,150),(141,189),(153,227)]):
        art += bean(left, top, 3+index%3, .23, index*49)
    art += stroke('M66 190Q60 141 91 99Q122 80 158 159', RUST, 2, True)
    for top in [158, 191, 224]:
        art += stroke(f'M286 {top}q-30 -22 -53 0t-58 0', RUST, 2, True)
    for distance in [0, 14, 28]:
        art += stroke(f'M{217+distance} 70l-12 12l7 8l-15 17', RUST, 2, True)
    for top, path, title, note in [(66,'M246 89L320 51H359','辐射','高温筒壁'),(184,'M272 193H361','对流','热空气流动'),
                                    (296,'M191 319L327 290H359','传导','接触筒壁')]:
        art += stroke(path, '#796447', 1.5)
        art += label(445, top, title, 25) + label(445, top+32, note, 20, RUST)
    return drawing(2, 362, art, '滚筒横截面示意。抄板带起豆子，图中热风箭头只表示局部流动。')


def machines():
    art = ''
    for index, title in enumerate(['滚筒', '流化床', '喷动床']):
        left = 96 + index*184
        art += f'<g transform="translate({left} 20)">'
        if index == 0:
            art += '<circle cy="97" r="75" stroke="#765236" stroke-width="6" fill="#ead8ae"/>'
            art += stroke('M-57 145l23 -13M-44 38l13 21M65 61l-25 3', '#765236', 6)
            art += stroke('M-50 110Q-61 34 -8 52Q15 57 26 95', RUST, 3, True)
            positions = [(-49,78),(-35,82),(-23,102),(-10,122),(-20,142),(2,145),(27,140),(45,127)]
        else:
            base = 61 if index == 1 else 12
            art += stroke(f'M-69 20V119L-{base} 168H{base}L69 119V20', '#765236', 5)
            if index == 1:
                positions = [(column*32-47, 53+row*36+column%2*14) for row in range(3) for column in range(4)]
                for offset in [-31,0,31]:
                    art += stroke(f'M{offset} 194V32', RUST, 2, True)
            else:
                positions = [(-42,75),(-44,108),(-28,129),(41,83),(43,112),(30,134),(0,95),(0,61),(-20,32),(22,34)]
                for side in [-1,1]:
                    art += stroke(f'M0 191V38Q0 0 {side*52} 45V94', RUST, 2.5, True)
        for offset, (across, down) in enumerate(positions):
            art += bean(across, down, 4, .19, offset*73)
        art += label(0, 231, title, 23) + '</g>'
    return drawing(3, 279, art, '豆子怎样翻动：筒壁带动、气流托起、中央喷升后回落。')


def pores():
    art = ''
    for index, (left, radius, title) in enumerate([(136, 5, '生豆'), (424, 14, '熟豆')]):
        art += bean(left, 86, index*5, .9+index*.24, 70, True)
        art += stroke(f'M{left-20} 112l-77 50M{left+20} 112l77 50', '#876544', 1.4)
        art += box(left-109, 162, 218, 127, ['#b6bd86','#975833'][index])
        for row in range(3):
            for column in range(5):
                across = left-88+column*41+row%2*11
                down = 187+row*38
                art += f'<ellipse cx="{across}" cy="{down}" rx="{radius+column%3}" ry="{radius+row%2}" fill="#53341f" stroke="#f7dfaa" stroke-width="2"/>'
        art += label(left, 327, title, 23)
    return drawing(4, 350, art, '豆体与局部孔隙示意。下方表示组织的疏松程度，不是显微照片。')


def crack():
    art = ''
    for index, title in enumerate(['内部受压', '局部开裂', '裂隙增多']):
        left = 100+180*index
        art += bean(left, 99, 3+index*2, 1.28, 0, True)
        if index == 0:
            for side in (-1,1):
                art += stroke(f'M{left} {99+side*24}v{side*53}', RUST, 3, True)
        else:
            art += stroke(f'M{left} 90l9 -21l-12 -9l11 -25', '#ffeac2', 3)
            if index == 2:
                art += stroke(f'M{left} 92l22 19l-10 16l16 25M{left+18} 110l28 -5', '#ffeac2', 3)
            for offset in [-12, 0, 12]:
                art += stroke(f'M{left+offset} 27l{offset/2} -14', RUST)
        art += label(left, 205, title)
    return drawing(5, 231, art, '受热与开裂的示意过程。裂纹的数目和位置不能用来判定一爆或二爆。')


def browning():
    art = box(30, 20, 210, 62) + box(320, 20, 210, 62)
    art += label(135, 60, '还原糖的羰基') + label(425, 60, '氨基酸的氨基') + label(280, 60, '＋', 28, RUST)
    art += stroke('M135 82V103H425V82M280 103V127', RUST, 2, True)
    art += box(135, 128, 290, 57, '#e1e8cb') + label(280, 164, '重排、断裂等反应')
    for left, title, colour in [(135,'褐色大分子','#f0d1a5'),(425,'挥发性小分子','#ece7c9')]:
        art += stroke(f'M280 185V205H{left}V225', RUST, 2, True)
        art += box(left-110, 227, 220, 58, colour) + label(left, 264, title)
    return drawing(6, 310, art, '美拉德反应的两类产物。形成颜色和香气的路径彼此交织。')


def sugar():
    art = ''
    for index, (start, end) in enumerate([('糖受热', '焦糖化'), ('还原糖与氨基化合物', '美拉德反应')]):
        top = 22+index*86
        art += box(22, top, 254, 61) + label(149, top+39, start)
        art += stroke(f'M284 {top+31}H357', RUST, 2, True)
        art += box(365, top, 172, 61, '#efd6ac') + label(451, top+39, end)
    return drawing(7, 190, art, '两类褐变的区别在于反应起点。图中只列主要参与物。')


def strecker():
    art = label(280, 43, '亮氨酸 · 六个碳', 23)
    art += label(280, 89, '(CH₃)₂CH—CH₂—CH(NH₂)—<tspan fill="#a63c1c" font-weight="bold">COOH</tspan>', 27)
    art += stroke('M280 107V172', RUST, 2, True)
    art += label(301, 146, '与 α-二羰基化合物反应', 20, PINE, 'start')
    art += stroke('M280 138H178', RUST, 2, True) + label(132, 146, 'CO₂', 24, RUST)
    art += label(280, 215, '(CH₃)₂CH—CH₂—CHO', 27)
    art += label(280, 259, '3-甲基丁醛 · 五个碳', 23)
    return drawing(8, 286, art, '亮氨酸的六个碳：羧基中的碳进入二氧化碳，其余五个留在醛中。图中省略其他产物。')


def ring(kind):
    art = ''
    if kind == 'furan':
        art = stroke('M-13 -32L-46 -7L-28 46H28L46 -7L13 -32M-36 -4L-22 36M36 -4L22 36M46 -7L75 -24')
        return art + label(0, -31, 'O', 23) + label(79, -18, 'CH₂SH', 22, RUST, 'start')
    if kind == 'guaiacol':
        art = stroke('M0 -48L42 -24V24L0 48L-42 24V-24ZM0 -48V-65M42 -24L70 -41')
        art += '<circle r="28" stroke="#234d3d" stroke-width="2" fill="none"/>'
        return art + label(0, -69, 'OH', 22, RUST) + label(75, -36, 'OCH₃', 22, RUST, 'start')
    art += label(0, -39, 'N' if kind == 'pyrazine' else 'O', 23)
    art += stroke('M-12 -41L-42 -24V24L-12 41M12 -41L42 -24V24L12 41M42 -24L70 -41M42 24L70 41')
    if kind == 'pyrazine':
        art += label(0, 56, 'N', 23)
        art += stroke('M-12 -32L-34 -19M34 -19V19M-34 19L-12 32M-42 24L-68 41')
        art += label(-71, 49, 'H₃C', 22, RUST, 'end')
        art += label(74, -35, 'CH₂CH₃', 22, RUST, 'start') + label(74, 49, 'CH₃', 22, RUST, 'start')
    else:
        art += stroke('M-12 41L0 48L12 41M-34 -19V19M34 -19V19M-4 46V68M4 46V68')
        art += label(0, 89, 'O', 22) + label(74, -35, 'CH₃', 22, RUST, 'start') + label(74, 49, 'OH', 22, RUST, 'start')
    return art


def molecules(second=False):
    rows = [('furan','2-呋喃甲硫醇','烘焙咖啡'), ('maltol','麦芽酚','焦糖、甜香'), ('guaiacol','愈创木酚','烟熏')] if second else [
        ('(CH₃)₂CH—CH₂—CHO','3-甲基丁醛','麦芽'), ('CH₃—CO—CO—CH₃','2,3-丁二酮','黄油'),
        ('pyrazine','2-乙基-3,5-二甲基吡嗪','烘烤、坚果')]
    step = 177 if second else 140
    art = ''
    for index, (formula, title, scent) in enumerate(rows):
        top = step*index
        if index:
            art += stroke(f'M25 {top}H535', '#bfae91', 1)
        center = top + step//2
        if formula.startswith(('(', 'CH')):
            art += label(157, center+7, formula, 22, RUST)
        else:
            offset = {'maltol': -16, 'guaiacol': 16}.get(formula, 0)
            art += f'<g transform="translate(133 {center+offset})">{ring(formula)}</g>'
        art += label(417, center-7, title, 20) + label(417, center+32, scent, 22, RUST)
    note = '结构简式与常见气味联想。气味会随浓度和介质改变。' if not second else '环上的折点代表碳原子，杂原子另标。愈创木酚的苯环用内圆表示。'
    return drawing(10 if second else 9, 3*step, art, note)


def omission():
    art = ''
    for index, title in enumerate(['完整模型', '减去一种']):
        left = 40+270*index
        for spot in range(27):
            across = left+24*(spot%9)
            down = 38+29*(spot//9)
            colour = ['#ab642b','#57705a','#d8ae57','#8f4632'][spot%4]
            fill = 'none' if index and spot == 13 else colour
            art += f'<circle cx="{across}" cy="{down}" r="8" fill="{fill}" stroke="{colour}"/>'
        art += label(left+96, 149, title)
    return drawing(11, 180, art, '香气缺失试验示意。每个圆点代表一种成分，空圈表示被拿掉的成分。')


def acids():
    art = label(280, 36, '甲酸与乙酸的含量变化', 24)
    for index, title in enumerate(['烘焙初期', '中等烘焙', '继续加热']):
        left = 91+index*189
        art += bean(left, 110, 1+index*3, .71, 17) + label(left, 190, title)
    art += stroke('M140 125L229 83', RUST, 3, True) + stroke('M331 83L420 125', RUST, 3, True)
    art += label(169, 77, '增加', 19, RUST) + label(390, 77, '减少', 19, RUST)
    return drawing(12, 211, art, '一项试验中两种酸的变化方向。箭头不表示幅度，也不代表总酸度。')


def bitter():
    art = ''
    for index, (name, note) in enumerate([('绿原酸类','生豆中已有'),('绿原酸内酯','浅烘至中烘时易形成'),('后续转化产物','部分产物的苦味更尖锐')]):
        top = 17+index*95
        art += box(28, top, 504, 61, ['#e3e8ca','#f3d6a2','#e8bf97'][index])
        art += label(144, top+39, name, 21) + label(393, top+39, note, 20, RUST)
        if index < 2:
            art += stroke(f'M145 {top+62}v30', RUST, 2, True)
    return drawing(13, 289, art, '部分绿原酸的转化路径。箭头表示化学变化，不表示苦味强度。')


def profile(rate=False):
    log = json.loads((Path(__file__).resolve().parents[1] / 'data/haiti_roast.json').read_text())
    samples = [(seconds, (temp-32)/1.8) for seconds, temp in log['samples']]
    start, stop = [samples[index-log['first_index']] for index in log['first_crack']]
    end = samples[-1]
    if rate:
        samples = [(time, temp) for time, temp in samples if 303 <= round(time) <= 363]
        first, last, low, high = 303, 363, 200, 210
        ticks = [303, 318, 333, 348, 363]
    else:
        first, last, low, high = 0, end[0], 80, 230
        ticks = [0, 120, 240, 360, 461]

    def across(time):
        return 65+443*(time-first)/(last-first)

    def down(temp):
        return 322-220*(temp-low)/(high-low)

    art = label(25, 78, '℃') + label(503, 390, '分 : 秒', 19)
    if not rate:
        art += f'<rect x="{across(start[0])}" y="91" width="{508-across(start[0])}" height="231" fill="#f2d4aa"/>'
    for temp in range(low, high+1, (high-low)//5):
        art += stroke(f'M65 {down(temp)}H508', '#c8b499', 1)
        art += label(54, down(temp)+6, temp, 19, PINE, 'end')
    for tick in ticks:
        art += label(across(tick), 352, f'{tick//60}:{tick%60:02}', 20)
    points = ' '.join(f'{across(time):.2f},{down(temp):.2f}' for time, temp in samples)
    art += f'<polyline points="{points}" fill="none" stroke="#305747" stroke-width="3"/>'
    if rate:
        art += label(280, 44, '一分钟内的温度变化', 24)
        marks = [(samples[0], 128, 258, '200.76 ℃'), (samples[-1], 419, 92, '207.92 ℃')]
    else:
        art += label(280, 36, '海地 · Baptiste　2021.02.09', 24)
        art += label(444, 78, '发展阶段', 21, RUST)
        marks = [(samples[0], 169, 267, '投豆'), (start, 280, 93, '一爆始'),
                 (stop, 380, 231, '一爆止'), (end, 491, 282, '出豆')]
    for (time, temp), left, top, title in marks:
        art += stroke(f'M{across(time)} {down(temp)}L{left} {top+9 if top<down(temp) else top-25}', RUST, 1.5)
        art += f'<circle cx="{across(time)}" cy="{down(temp)}" r="5" fill="{RUST}"/>'
        art += label(left, top, title, 21, RUST)
    if rate:
        return drawing(15, 409, art, '5 分 03 秒至 6 分 03 秒的局部曲线。读数保留两位小数以便计算，不代表仪器精度。')
    for index, (event, name) in enumerate([(start, '一爆始'), (stop, '一爆止'), (end, '出豆')]):
        left = 103+index*177
        minutes, seconds = divmod(round(event[0]), 60)
        art += label(left, 428, f'{name} {minutes}:{seconds:02}', 21)
        art += label(left, 461, f'{event[1]:.1f} ℃', 22, RUST)
    return drawing(14, 490, art, '第二路探针的 457 个采样点。色带从一爆开始延伸至出豆。')


def colour_scale():
    art = ''
    for left, title in [(93,'教学分级'), (230,'整豆'), (349,'剖面'), (469,'咖啡粉')]:
        art += label(left, 40, title, 23)
    for index, name in enumerate(['极浅','浅','中浅','中','中深','深','极深']):
        tone = 2+index
        top = 105+index*83
        art += stroke(f'M24 {top-43}H536', '#c9bba2', 1) + label(93, top+8, name, 23)
        art += bean(230, top, tone, .72, 64) + bean(349, top, tone, .67, 86, True)
        art += (f'<ellipse cx="469" cy="{top}" rx="43" ry="28" fill="{COLOURS[tone]}"/>'
                f'<ellipse cx="469" cy="{top}" rx="43" ry="28" fill="url(#grounds)"/>')
    pattern = ('<defs><pattern id="roast16-grounds" width="13" height="11" patternUnits="userSpaceOnUse">'
               '<path d="M1 1l3 1 -2 2zM7 6l4 1 -1 3zM3 9h2l-1 2z" fill="#1f1108" opacity=".48"/>'
               '<path d="M5 5l2 -2M11 2l1 2M0 7l2 -1" stroke="#ffe6a2" opacity=".48"/></pattern></defs>')
    return drawing(16, 658, pattern + art, '同一色阶的三种观察方式。示意色不作测色标准，剖面仅示意内外色差。')


def taste():
    art = label(85, 39, '较浅') + label(475, 39, '较深')
    for index in range(7):
        art += bean(83+index*65, 87, 2+index, .46, 44)
    art += stroke('M68 132H494', RUST, 2, True)
    for index, (name, change) in enumerate([('苦味','增强'),('酸感、果味、甜感','减弱')]):
        top = 190+index*59
        art += label(43, top, name, 22, PINE, 'start') + label(469, top, change, 22, RUST)
        art += stroke(f'M278 {top-7}H406', RUST, 2, True)
    return drawing(17, 278, art, '八项试验中烘色加深时的感官评分趋势，不表示各项变化的幅度。')


def valve():
    art = ''
    for index, name in enumerate(['压差较大 · 开启','压差减小 · 闭合']):
        left = 142+index*276
        art += f'<g transform="translate({left} 0)">'
        art += label(0, 37, '袋外', 19)
        art += stroke('M-120 86H-94V53H-20M20 53H94V86H120M-94 86V144H-16M16 144H94V86', '#71543d', 7)
        art += stroke('M-66 121Q0 81 66 121' if not index else 'M-66 136.5H66', PINE, 9)
        if not index:
            art += stroke('M0 201V127Q-2 113 -58 132Q-90 141 -76 92L-9 73V44', RUST, 2.5, True)
        else:
            art += stroke('M0 201V153', RUST, 2.5, True)
        art += label(0, 232, '袋内', 19) + label(0, 275, name, 22) + '</g>'
    return drawing(18, 301, art, '一种单向排气阀的简化截面。绿色为阀片，箭头表示袋内气体的流动方向。')


def gas():
    art = bean(138, 132, 5, 1.27, 65, True)
    art += stroke('M136 143l19 -21l-22 -16l18 -12l-22 -17V27', RUST, 3, True)
    for index in range(8):
        left = 332+index%4*45
        top = 111+index//4*74
        art += f'<path d="M{left} {top}l11 -30l24 16l-12 22Z" fill="{COLOURS[4+index%3]}"/>'
        art += stroke(f'M{left+16} {top-8}l-7 -14V{top-63}', RUST, 2, True)
    art += label(138, 245, '完整的豆子') + label(413, 245, '研磨后的颗粒')
    return drawing(19, 273, art, '研磨增加了暴露的表面积，气体扩散到表面的距离也缩短了。')


ROAST_PLATES = {
    'roast_map': roadmap, 'roast_stages': stages, 'roast_drum': drum,
    'roast_machines': machines, 'roast_pores': pores, 'roast_crack': crack,
    'roast_brown': browning, 'roast_sugar': sugar, 'roast_strecker': strecker,
    'roast_molecules': molecules, 'roast_rings': lambda: molecules(True),
    'roast_omission': omission, 'roast_acid': acids, 'roast_bitter': bitter,
    'roast': profile, 'roast_rate': lambda: profile(True), 'roast_scale': colour_scale,
    'roast_taste': taste, 'roast_valve': valve, 'roast_gas': gas
}
