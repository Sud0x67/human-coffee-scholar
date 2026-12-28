from botanical import label, leader, plate, scar, specimen, surface


def caption(left, top, words, size=21):
    return f'<text x="{left}" y="{top}" text-anchor="middle" font-size="{size}">{words}</text>'


def drawing(number, height, content, note):
    return plate(f'mill{number}', number, height, content, note, chapter=6)


def cherry(left, top, color='skin', scale=1):
    shape = surface('ellipse rx="45" ry="52"', color, 'cherry')
    return (f'<g transform="translate({left} {top}) scale({scale})">{shape}'
            f'<g transform="translate(0 -51) scale(.65)">{scar()}</g>'
            '<path d="M-32 -9Q-32 -31 -10 -39Q-23 -29 -32 -9" fill="#fff6cd" opacity=".8"/></g>')


def processing_map():
    def topic(number, left, top, width, height, title, note, icon='', fill='#fffbef', extra=''):
        target = f'chapter6-{number}'
        center = width // 2
        baseline = height - (80 if extra else 48)
        return (f'<a href="#{target}" transform="translate({left} {top})" aria-label="第{number}节：{title}">'
                f'<rect width="{width}" height="{height}" rx="9" fill="{fill}" stroke="#b8a682"/>'
                f'{icon}<text x="{center}" y="{baseline}" text-anchor="middle" font-size="23" font-weight="bold">'
                f'<tspan fill="#944922" font-family="Georgia">6.{number}　</tspan>{title}</text>'
                f'{caption(center, height-49, extra, 20) if extra else ""}'
                f'{caption(center, height-17, note, 20)}</a>')

    def band(top, title, color):
        return (f'<path d="M24 {top}h90m332 0h90" stroke="{color}" stroke-width="2"/>'
                f'<g fill="{color}" font-weight="bold">{caption(280, top+8, title, 24)}</g>')

    art = band(34, '一　咖啡果的加工过程', '#844726')
    art += ('<path d="M280 140V200M104 216V200H456V216M280 200V216'
            'M104 384V401H456V384M280 384V419" stroke="#44674e" stroke-width="2.5" fill="none"/>'
            '<rect x="100" y="145" width="360" height="44" fill="#f6efdd"/>')
    art += topic(1, 104, 60, 352, 82, '采摘与分选', '挑选成熟果，分出浮果')
    art += caption(280, 174, '开始干燥时，种子外面留着什么？')
    for index, (name, note, kind) in enumerate([('日晒', '保留整颗果实', 'skin'),
                                               ('水洗', '洗去黏液，留壳', 'shell'),
                                               ('蜜处理', '留黏液，也留壳', 'gel')]):
        icon = cherry(80, 51, scale=.69)
        if index:
            icon = ''.join(specimen(kind, 80+side*19, 51, .42, side*10, .83) for side in (-1, 1))
        art += topic(index+2, 24+index*176, 216, 160, 168, name, note, icon)
    art += topic(5, 70, 419, 420, 82, '干燥、脱壳与分级', '检查水分，筛选生豆，装袋储存')
    art += band(542, '二　咖啡处理背后的科学', '#345e47')
    art += topic(6, 24, 574, 250, 93, '咖啡发酵的科学', '水槽里的对照试验', fill='#e5eddf')
    art += topic(7, 286, 574, 250, 93, '风味的形成', '日晒咖啡的水果香', fill='#e5eddf')
    art += band(711, '三　咖啡处理工艺图鉴', '#844726')
    art += topic(8, 24, 743, 512, 125, '八种工艺改变了什么？',
                 '温度控制、外源材料、脱壳时机', fill='#f9e6cb', extra='发酵环境、微生物与发酵阶段')
    return (f'<figure class="botany processing-map" id="processing-map"><svg viewBox="0 0 560 896" '
            f'role="group" aria-label="第六章思维导图，按节跳转" fill="#163c30"><defs>'
            f'<linearGradient id="map-skin"><stop stop-color="#f4884a"/><stop offset="1" stop-color="#8f2316"/></linearGradient>'
            f'<linearGradient id="map-shell"><stop stop-color="#fff2cc"/><stop offset="1" stop-color="#a56c37"/></linearGradient>'
            f'<linearGradient id="map-gel"><stop stop-color="#fffad1"/><stop offset="1" stop-color="#d9a947"/></linearGradient>'
            f'<pattern id="map-grain" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M2 2l2 -1" stroke="#784a26" opacity=".4"/></pattern>'
            f'</defs><rect width="560" height="896" fill="#f6efdd"/>{art.replace("url(#", "url(#map-")}</svg>'
            '<figcaption>第六章思维导图　数字为节次。三条路线中，发酵都可能与干燥重叠。</figcaption></figure>')


def ripeness():
    artwork = ''
    for index, (color, title) in enumerate([('stem','青果'), ('pulp','转色'), ('skin','红熟'), ('gel','黄熟')]):
        left = 70 + index * 140
        fruit = cherry(left, 90, color)
        if index == 3:
            fruit = fruit.replace('url(#gel)', 'url(#yellow)')
            artwork += ('<defs><linearGradient id="mill1-yellow" x2="80%" y2="75%">'
                        '<stop stop-color="#fff9ac"/><stop offset=".55" stop-color="#f8d02a"/>'
                        '<stop offset="1" stop-color="#c59109"/></linearGradient></defs>')
        artwork += fruit + caption(left, 184, title)
    artwork += '<path d="M24 210H392M446 210H534" stroke="#986036"/>'
    return drawing(1, 270, artwork + caption(208, 245, '红果品种的成熟过程') + caption(490, 245, '黄果品种'),
                   '以两类果色为例。右边的黄果已经成熟，不能按左边的色序挑选。')


def flotation():
    artwork = ('<path d="M42 92H348V238H42Z" fill="#bbd8ce"/>'
               '<path d="M42 28V238H348V28M32 30H52M338 30H358" stroke="#63452e" stroke-width="5" fill="none"/>')
    for left, top, color in [(90,87,'skin'), (178,84,'shell'), (286,90,'skin'), (200,166,'skin'),
                             (67,213,'skin'), (121,213,'stem'), (175,213,'skin'), (229,213,'skin'), (283,213,'skin')]:
        artwork += cherry(left, top, color, .45)
    artwork += surface('path d="M117 91Q128 65 156 83Q152 101 117 91Z"', 'stem', 'leaf')
    artwork += ('<path d="M111 94L151 83" stroke="#384628" stroke-width="2"/>'
                '<circle cx="171" cy="78" r="4" fill="#3a271b" stroke="#ba895a"/>'
                '<path d="M45 92H346" stroke="#376e68" stroke-width="2"/>')
    for level, name, english in [(80,'浮果','Floaters'), (213,'沉果','Sinkers')]:
        artwork += leader(285, level, 395, level, english) + label(408, level+4, name, english, 'start')
    return drawing(2, 274, artwork, '浮选槽示意。浮果中既有带虫孔的果子，也有外观完好的红果。沉果中仍可能混有青果。')


def section(left, top, method):
    artwork = f'<g transform="translate({left} {top})">'
    if method == 'natural':
        for color, radius in [('skin', 83), ('pulp', 75)]:
            artwork += surface(f'circle r="{radius}"', color, color)
    for side in (-1, 1):
        gap = 1 if method == 'natural' else 12
        artwork += f'<g transform="scale({side} 1) translate({gap} 0)">'
        for color, radius, edge in [('gel', 65, 0), ('shell', 54, 6), ('film', 46, 12), ('seed', 42, 16)]:
            if color == 'gel' and method == 'washed':
                continue
            shape = f'path d="M{edge} -{radius}C{radius*1.25} -{radius} {radius*1.25} {radius} {edge} {radius}Z"'
            artwork += surface(shape, color, color)
        artwork += '</g>'
    return artwork + '</g>'


def routes():
    artwork = ''
    for index, (name, english, outer) in enumerate([('日晒', 'Natural', '保留果皮果肉'),
                                                   ('水洗', 'Washed', '去胶，留壳'),
                                                   ('蜜处理', 'Honey', '留胶，留壳')]):
        left = 94 + 186 * index
        artwork += label(left, 34, name, english)
        artwork += section(left, 160, english.lower())
        artwork += caption(left, 278, outer, 20)
    artwork += '<path d="M20 296H540" stroke="#b29667"/>'
    for index, (color, name) in enumerate([('skin','果皮'),('pulp','果肉'),('gel','黏液'),
                                           ('shell','内果皮'),('film','银皮'),('seed','胚乳')]):
        row, column = divmod(index, 3)
        left, top = 55 + column*186, 323 + row*36
        artwork += surface(f'circle cx="{left}" cy="{top}" r="11"', color, color)
        artwork += caption(left+49, top+7, name, 20)
    return drawing(3, 386, artwork, '干燥前的横切示意。每栏均画两粒种子。右边两栏把豆粒分开摆放，便于看清外层。各层厚度不按比例。')


def process_steps(number, middle, dry, note):
    artwork = ''
    stages = [('skin', '鲜果'), middle, dry, ('green', '脱壳生豆')]
    for index, (kind, name) in enumerate(stages):
        left = 70 + index*140
        if index:
            artwork += caption(left-70, 94, '→', 25)
        if kind == 'skin':
            artwork += cherry(left, 86, scale=1.05)
        elif kind == 'dry':
            artwork += surface(f'ellipse cx="{left}" cy="86" rx="37" ry="43"', 'shell', 'dry')
            artwork += f'<ellipse cx="{left}" cy="86" rx="37" ry="43" fill="#4a2719" opacity=".85"/>'
            for shift in range(-3, 4):
                artwork += f'<path d="M{left+shift*6} 53q{shift*7} 20 3 34t-4 32" stroke="#b98b5d" fill="none"/>'
        else:
            for side in (-1, 1):
                artwork += f'<g transform="translate({left+side*24} 86) rotate({side*6})">'
                if kind in ('gel', 'crust'):
                    artwork += surface('ellipse rx="23" ry="45"', 'gel' if kind == 'gel' else 'shell', 'mucilage')
                artwork += specimen('green' if kind == 'green' else 'shell', 0, 0, .47, breadth=.76)
                if kind == 'gel':
                    artwork += '<path d="M-17 -9Q-14 -34 -4 -37" stroke="#fff" stroke-width="4" fill="none"/>'
                if kind == 'crust':
                    artwork += '<ellipse rx="23" ry="45" fill="#853716" opacity=".45"/>'
                artwork += '</g>'
        artwork += caption(left, 182, name, 21)
    artwork += '<path d="M149 213v10H411v-10" fill="none" stroke="#92582e" stroke-width="2"/>'
    artwork += caption(280, 252, '干燥前后', 20)
    return drawing(number, 275, artwork, note)


def fruit_aroma():
    artwork = section(116, 124, 'natural')
    artwork += leader(161, 74, 242, 40, 'pulp')
    artwork += leader(148, 142, 242, 166, 'seed')
    artwork += ('<path d="M78 69L88 103" stroke="#833d24" fill="none" stroke-width="3" stroke-dasharray="5 4"/>'
                '<path d="M82 102L91 112L93 99Z" fill="#833d24"/>')
    for top, words, detail in [(48, '果肉与黏液', '微生物利用糖，产生乙醇等'),
                               (174, '种子', '失水过程中仍有代谢活动')]:
        artwork += caption(389, top, words, 23) + caption(389, top+35, detail, 20)
    artwork += '<path d="M20 240H540" stroke="#bc9c70"/>'
    artwork += specimen('green', 66, 306, .51, 20)
    artwork += caption(117, 313, '→', 26) + specimen('green', 170, 306, .51, 20)
    artwork += '<ellipse cx="170" cy="306" rx="27" ry="40" transform="rotate(20 170 306)" fill="#532815" opacity=".82"/>'
    artwork += caption(389, 295, '烘焙', 23) + caption(389, 329, '部分挥发物散失，新的香气生成', 19)
    return drawing(13, 369, artwork, '整果干燥与烘焙。虚线示意部分物质可能向种子迁移，不代表果汁直接渗入。')


def berries():
    berry = surface('path d="M-42 -16C-40 -55 39 -54 42 -16Q40 17 7 46Q0 52 -9 44Q-41 15 -42 -16Z"', 'skin', 'strawberry')
    for row, count in enumerate([5, 6, 5, 4, 2]):
        for column in range(count):
            berry += f'<ellipse cx="{13*(column-(count-1)/2)}" cy="{row*14-22}" rx="1.7" ry="3" fill="#ffda83" stroke="#8e4923"/>'
    berry += surface('path d="M0 -39L-37 -46L-21 -35L-39 -24L-9 -32L-2 -15L7 -32L34 -24L21 -37L34 -47L4 -40L6 -54H1Z"', 'stem', 'calyx')
    artwork = f'<g transform="translate(106 73) rotate(13)">{berry}</g>'
    artwork += cherry(264, 68, scale=.78) + cherry(312, 82, scale=.68)
    artwork += surface('path d="M264 30Q271 17 310 12L283 24L310 49L302 49L277 26Z"', 'stem', 'pedicel')
    for left, top in [(444,57), (480,87), (421,90)]:
        artwork += f'<g transform="translate({left} {top})"><circle r="31" fill="#465c78" stroke="#253349"/>'
        artwork += '<circle cx="-6" cy="-6" r="24" fill="#758aa1"/><circle r="31" fill="url(#grain)"/>'
        artwork += '<path d="M-9 -22L-4 -15L6 -18L2 -10L8 -4L-2 -5L-6 2L-10 -7L-19 -9L-11 -13Z" fill="#293144"/></g>'
    return artwork + caption(106,149,'草莓') + caption(285,149,'咖啡果') + caption(451,149,'蓝莓')


def ester(position, top):
    branch = 280 - 75*(position-1)
    groups = ['CH₃', 'CH₂', 'CH₂', 'C', 'O', 'CH₂', 'CH₃']
    groups[4-position] = 'CH'
    widths = {'C': 11, 'O': 12, 'CH': 20, 'CH₂': 26, 'CH₃': 26}
    artwork = f'<g transform="translate(0 {top})" font-family="Georgia, serif" font-size="25" text-anchor="middle">'
    for index, group in enumerate(groups):
        left = 55 + 75*index
        if index:
            start = left - 75 + widths[groups[index-1]]
            artwork += f'<path d="M{start} 0H{left-widths[group]}" stroke="#233a2c" stroke-width="2"/>'
        artwork += f'<text x="{left}" y="8">{group}</text>'
    artwork += ('<path d="M277 -14V-32M283 -14V-32" stroke="#233a2c" stroke-width="2"/>'
                '<text x="280" y="-38">O</text>')
    artwork += f'<path d="M{branch} 13V32" stroke="#993b20" stroke-width="2"/><text x="{branch}" y="55" fill="#993b20">CH₃</text></g>'
    return artwork


def berry_esters():
    artwork = berries()
    for position, top in [(2, 233), (3, 389)]:
        artwork += f'<path d="M20 {top-68}H540" stroke="#bc9c70"/>'
        artwork += ester(position, top)
        artwork += caption(417, top+50, f'{position}-甲基丁酸乙酯', 21)
    return drawing(14, 464, artwork, '两种酯的结构简式。赭色为支链甲基，图中不区分立体构型。')


def parchment():
    artwork = ''
    for index, (kind, name, english) in enumerate([('shell', '带壳豆', 'Parchment'),
                                                    ('film', '银皮包裹', 'Silverskin'),
                                                    ('green', '生豆', 'Green coffee')]):
        left = 92 + 188*index
        artwork += specimen(kind, left, 101, .84, 8)
        artwork += label(left, 211, name, english)
    return drawing(8, 257, artwork, '同一粒豆从外到内的三种外观。中图特意画出完整银皮，实际脱壳时银皮常已部分脱落。')


def metabolism():
    artwork = ''
    for color, radius in [('gel',103), ('shell',89), ('film',79), ('seed',74)]:
        artwork += surface(f'ellipse cx="131" cy="158" rx="{radius}" ry="{radius+23}"', color, color)
    artwork += leader(202, 81, 283, 54, 'gel') + leader(161, 168, 283, 192, 'seed')
    artwork += label(300, 53, '黏液中的微生物', 'Microbial activity', 'start')
    artwork += caption(403, 114, '利用糖，产生酸、醇等')
    artwork += label(300, 194, '种子自身的代谢', 'Seed metabolism', 'start')
    artwork += caption(402, 255, '随氧气和水分变化')
    return drawing(11, 313, artwork, '以水洗去胶前的带胶豆为例。最外层是黏液，浅绿色部分是种子里的胚乳。')


def study():
    artwork = caption(280, 36, '厄瓜多尔 · 铁皮卡 · 同一槽带胶豆')
    artwork += '<path d="M130 85H490M130 77V93M220 77V93M490 77V93" stroke="#674d32" fill="none"/>'
    for left, words in [(130,'开始'), (220,'16 小时'), (490,'64 小时')]:
        artwork += caption(left, 73, words, 19)
    for index, (length, name, color) in enumerate([(90, '先取一半', '#986233'), (360, '余下一半', '#295746')]):
        top = 122 + index * 64
        artwork += caption(66, top+7, name)
        artwork += f'<rect x="130" y="{top-12}" width="{length}" height="24" fill="{color}"/>'
    artwork += caption(280, 251, '取出后分别清洗、浸泡、干燥，再烘焙品评')
    return drawing(12, 280, artwork, '横条只表示水中发酵的时间。两组同时开始，后一组共发酵 64 小时。')


def tank():
    artwork = ('<path d="M44 276V82Q44 49 80 49H258Q294 49 294 82V276Z" fill="#e4dcc4" stroke="#705a3b" stroke-width="4"/>'
               '<path d="M90 49V30H245V49M75 30H260M52 277V300M285 277V300" fill="none" stroke="#705a3b" stroke-width="6"/>')
    for row in range(5):
        for column in range(7):
            artwork += cherry(67+column*33+row%2*6, 255-row*36, 'skin', .345)
    artwork += leader(173, 79, 332, 67, 'gas') + label(342,72,'罐顶气体','Headspace','start')
    artwork += leader(251, 165, 332, 159, 'gap') + label(342,164,'果实间隙','Between cherries','start')
    artwork += leader(199, 255, 332, 247, 'fruit') + label(342,252,'完整咖啡果','Whole cherries','start')
    return drawing('15a', 317, artwork, '整果发酵罐示意。罐顶、果实之间和果肉内部的氧气条件可能不同。')


def detail(letter, heading, note):
    artwork = '<path d="M209 20V138" stroke="#bea47e" stroke-dasharray="3 4"/>'
    if letter == 'b':
        artwork += '<rect x="41" y="19" width="123" height="120" rx="15" fill="#dae5dc" stroke="#805831" stroke-width="3"/>'
        artwork += caption(103, 57, 'CO₂', 30)
        for left, top in [(73,111), (107,111), (141,111), (89,78), (124,78)]:
            artwork += cherry(left, top, scale=.33)
    elif letter == 'c':
        for left, top, angle in [(68,69,-30), (135,104,43), (145,44,55)]:
            artwork += f'<g transform="translate({left} {top}) rotate({angle})">'
            artwork += surface('ellipse rx="23" ry="29"', 'gel', 'cell')
            artwork += surface('ellipse cx="14" cy="-29" rx="11" ry="14"', 'pulp', 'bud') + '</g>'
    elif letter == 'd':
        artwork += cherry(56, 79, scale=.64) + cherry(154, 79, scale=.64) + caption(105, 86, '→', 25)
    elif letter == 'e':
        for left, color, temperature, level in [(60,'#a64e29','48 ℃',34), (150,'#376e68','4 ℃',70)]:
            artwork += f'<path d="M{left} 27V84" stroke="#d4c9af" stroke-width="14" stroke-linecap="round"/>'
            artwork += f'<path d="M{left} {level}V84" stroke="{color}" stroke-width="10" stroke-linecap="round"/>'
            artwork += f'<circle cx="{left}" cy="87" r="15" fill="{color}"/>'
            artwork += caption(left, 137, temperature, 24)
    elif letter == 'f':
        artwork += specimen('gel', 52, 84, .47, -14) + caption(96, 91, '＋', 24)
        artwork += '<circle cx="151" cy="82" r="39" fill="#fff3ce" stroke="#794538" stroke-width="7"/>'
        artwork += surface('circle cx="151" cy="82" r="29"', 'pulp', 'passionfruit')
        for offset in range(-2, 3):
            for row in range(-1, 2):
                artwork += f'<ellipse cx="{151+offset*10}" cy="{82+row*13+offset%2*4}" rx="3" ry="4" fill="#492d21"/>'
    else:
        for left in (54, 88):
            artwork += f'<g transform="translate({left} 25) rotate(-22)">'
            artwork += surface('rect width="27" height="113" rx="5"', 'shell', 'cinnamon')
            artwork += '<path d="M10 7V110M17 6V108" stroke="#74432b"/><ellipse cx="13" cy="4" rx="13" ry="5" fill="#67351c"/></g>'
        artwork += specimen('green', 163, 73, .41, 18)
    return drawing('15'+letter, 158, artwork + caption(382, 90, heading, 24), note)


def hulling():
    artwork = ''
    for index, (title, steps) in enumerate([('常规水洗', ['带壳干燥','脱壳','分选']), ('湿刨', ['初步干燥','脱壳','继续干燥'])]):
        top = 37 + 159*index
        artwork += caption(280, top, title)
        for column, words in enumerate(steps):
            left = 93 + 187*column
            color = '#854826' if column == 1 else '#295641'
            artwork += f'<rect x="{left-70}" y="{top+24}" width="140" height="59" rx="5" fill="{color}"/>'
            artwork += f'<text x="{left}" y="{top+61}" fill="#fff8e8" font-size="22" text-anchor="middle">{words}</text>'
            if column:
                artwork += caption(left-94, top+61, '→', 26)
    return drawing('15h', 308, artwork, '两条路线都从湿的带壳豆开始。赭色标出脱去内果皮的时刻。')


def dryers():
    artwork = ''
    for index, (title, english) in enumerate([('晒场', 'Patio'), ('高架晒床', 'Raised bed'), ('热风干燥', 'Heated air')]):
        top = 25 + index * 117
        artwork += f'<g transform="translate(0 {top})">'
        if index == 0:
            artwork += surface('rect x="36" y="52" width="269" height="21"', 'shell', 'floor')
        else:
            artwork += '<path d="M39 93V52H302V93M39 52V21M302 52V21" fill="none" stroke="#72482d" stroke-width="4"/>'
            artwork += '<path d="M43 52H298" stroke="#f9e8bd" stroke-dasharray="4 3" stroke-width="4"/>'
        for column in range(10):
            artwork += cherry(56+column*25, 37, 'skin', .26)
        if index == 1:
            artwork += '<path d="M70 75h195l-13 -6v12l13 -6" fill="#32695f" stroke="#32695f" stroke-width="3"/>'
        if index == 2:
            for left in range(80, 280, 45):
                artwork += f'<path d="M{left} 98v-40l-6 12h12l-6 -12" fill="#a04d2a" stroke="#a04d2a" stroke-width="3"/>'
        artwork += label(424, 45, title, english) + '</g>'
    return drawing(7, 380, artwork, '三种干燥条件的侧视图。中图床下通风，下图以从底部送风的固定床为例。')


def screens():
    artwork = ''
    for index, (opening, words) in enumerate([(12, '大孔筛'), (8, '小孔筛'), (0, '接盘')]):
        level = 62 + 100*index
        artwork += surface(f'rect x="31" y="{level-36}" width="302" height="73" rx="8"', 'shell', 'sieve')
        if opening:
            for left in range(55, 322, 36):
                for offset in (-16, 16):
                    artwork += f'<circle cx="{left}" cy="{level+offset}" r="{opening}" fill="#66492c"/>'
        for column in range(3):
            artwork += specimen('green', 107+74*column, level, .35-index*.07, 48-column*38)
        artwork += caption(444, level+5, words, 23)
    return drawing(9, 327, artwork, '筛网从上到下排列，图为逐层俯视。上层留住大粒，较小的落到下一层。大小不按实物比例。')


def defects():
    artwork = ''
    for index, (title, english) in enumerate([('正常豆','Sound'),('全黑豆','Full black'),('酸豆','Sour'),
                                               ('虫蛀豆','Insect damage'),('破碎豆','Broken'),('带壳豆','Parchment')]):
        left, top = 94+index%3*186, 80+index//3*208
        artwork += specimen('shell' if index == 5 else 'green', left, top, .78)
        if index in (1,2):
            color = '#211718' if index == 1 else '#a24a25'
            artwork += f'<ellipse cx="{left}" cy="{top}" rx="41" ry="62" fill="{color}" opacity=".84"/>'
        if index == 3:
            for offset, level in [(-20,-13), (14,26), (21,-21)]:
                artwork += f'<circle cx="{left+offset}" cy="{top+level}" r="5" fill="#301b0e" stroke="#c08a4e" stroke-width="2"/>'
        if index == 4:
            artwork += f'<path d="M{left-48} {top-15}l28 -8 12 17 15 -19 16 8 26 -15v-40h-97Z" fill="#f6efdd"/>'
        artwork += label(left, top+95, title, english)
    return drawing(10, 426, artwork, '常见外观示意。右下角是未脱净的带壳豆。颜色受光照和印刷影响，不作判级色标。')


PROCESS_PLATES = {
    'processing_map': processing_map,
    'fruit_aroma': fruit_aroma, 'berry_esters': berry_esters,
    'ripeness': ripeness, 'flotation': flotation, 'mill_routes': routes,
    'natural': lambda: process_steps(4, ('skin', '分选后整果'), ('dry', '干果'),
                                     '日晒。分选后整果干燥，最后一起脱去干果皮、果肉残余和内果皮。'),
    'washed': lambda: process_steps(5, ('shell', '洗净带壳豆'), ('shell', '干带壳豆'),
                                    '水洗。干燥前先去果皮、果肉和黏液，内果皮在干燥后才脱去。'),
    'honey': lambda: process_steps(6, ('gel', '带胶豆'), ('crust', '黏液已干'),
                                   '蜜处理。黏液随带壳豆一起干燥，残余物在脱壳时除去。图中只示一种颜色。'),
    'metabolism': metabolism, 'study': study, 'tank': tank, 'hulling': hulling,
    'carbonic': lambda: detail('b', '二氧化碳与整果', '气体环境与果实形态'),
    'starter': lambda: detail('c', '出芽的酵母', '放大示意，细胞大小不按比例'),
    'doubleferment': lambda: detail('d', '同一批整果，两段发酵', '例：拉丘梅卡的 777 批次'),
    'thermal': lambda: detail('e', '先热洗，后冷却', '数字为清洗用水的温度，非豆温。液柱高度仅作示意。'),
    'addition': lambda: detail('f', '带胶豆与西番莲果实', '例：米兰庄园的共发酵批次'),
    'aroma': lambda: detail('g', '肉桂香与肉桂', '感官描述和实际用料须分开记'),
    'dryers': dryers, 'screens': screens,
    'parchment': parchment,
    'defects': defects,
}
