from html import escape


def figure(content, caption, height=260):
    return f'<figure><svg viewBox="0 0 560 {height}" role="img" aria-label="{escape(caption)}" font-size="16" fill="#123e2e"><rect width="560" height="{height}" fill="#f4eddb"/>{content}</svg><figcaption>{caption}</figcaption></figure>'


def plot(values, limit, baseline, maximum, unit, caption):
    drawing = ''
    points = []
    for step in range(5):
        value = baseline + (maximum-baseline)*step/4
        top = 211-44*step
        drawing += f'<path d="M70 {top}h455" stroke="#d6cbb0"/><text x="15" y="{top+5}">{value:g}</text>'
    for step in range(6):
        left = 70+91*step
        drawing += f'<text text-anchor="middle" x="{left}" y="240">{step*limit//5}</text>'
    for seconds, value in values:
        left = 70+455*seconds/limit
        top = 211-176*(value-baseline)/(maximum-baseline)
        points.append(f'{left},{top}')
        drawing += f'<circle cx="{left}" cy="{top}" r="4" fill="#97351d"/>'
    return figure(drawing + f'<polyline points="{" ".join(points)}" fill="none" stroke="#97351d" stroke-width="2"/>', f'{caption}　横轴为秒，纵轴为{unit}。折线连接采样点。')


def geography():
    drawing = '<path d="M30 165H530" stroke="#ab7249" stroke-dasharray="5 4"/><text x="12" y="184">赤道</text>'
    for longitude in [-90,-60,-30,0,30,60,90,120]:
        left = 245 + 2.2 * longitude
        drawing += f'<path d="M{left} 38V280" stroke="#ddd1b6"/><text text-anchor="middle" x="{left}" y="25">{longitude}°</text>'
    for name,longitude,latitude,dx,dy in [('安提瓜',-90.7,14.6,-26,-13),('惠兰',-75.5,2.5,12,-4),('米纳斯吉拉斯',-45,-20,-34,25),('卢旺达',30,-2,-58,26),('肯尼亚',37,0,13,20),('耶加雪菲',38,6,10,-12),('苏门答腊',101,-1,-26,34),('孟连',99.6,22.3,-24,-12)]:
        left,top = 245+longitude*2.2,165-latitude*4.4
        drawing += f'<circle cx="{left}" cy="{top}" r="5" fill="#a73d22"/><text x="{left+dx}" y="{top+dy}">{name}</text>'
    return figure(drawing,'咖啡产地经纬示意图。负值指西经，位置取区域内代表点，南北比例放大两倍，不表示种植范围。',302)


def wheel():
    import math
    drawing = ''
    for index, (family, example, color) in enumerate([('果香','葡萄','#b95233'),('花香','茉莉','#82506b'),('香料','桂皮','#805238'),('烘烤','面包边','#b16b21'),('柑橘','橘皮','#556339'),('可可与甜香','焦糖','#1d6056')]):
        angle = index*math.pi/3
        start, end = angle-math.pi/6,angle+math.pi/6
        drawing += f'<path d="M280 175L{280+117*math.cos(start)} {175+117*math.sin(start)} A117 117 0 0 1 {280+117*math.cos(end)} {175+117*math.sin(end)}Z" fill="{color}" stroke="#f4eddb" stroke-width="3"/>'
        for radius, text, ink in [(80,family,'white'),(153,example,'#123e2e')]:
            drawing += f'<text text-anchor="middle" x="{280+radius*math.cos(angle)}" y="{181+radius*math.sin(angle)}" fill="{ink}">{text}</text>'
    return figure(drawing,'厨房香气练习图。沿着色块向外找实物，反方向练习归类。自编六组，非标准风味轮。',350)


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


def fruit():
    drawing = '<ellipse cx="166" cy="144" rx="124" ry="121" fill="#ac422c"/><ellipse cx="166" cy="144" rx="113" ry="110" fill="#e2a85b"/>'
    for transform in ('', 'translate(332 0) scale(-1 1)'):
        drawing += f'<g transform="{transform}"><path d="M160 56C45 55 45 233 160 232Z" fill="#b7c191" stroke="#f9e7b3" stroke-width="13"/><path d="M150 64C54 70 54 220 150 224Z" fill="none" stroke="#687353" stroke-width="3"/><ellipse cx="128" cy="206" rx="10" ry="6" fill="#556339"/></g>'
    for index, (name, left, top) in enumerate([('外果皮',236,49),('果肉与黏液层',252,88),('内果皮（羊皮层）',257,129),('银皮',245,157),('胚乳',213,182),('胚',204,206)]):
        baseline = 39+42*index
        drawing += f'<path d="M{left} {top}L336 {baseline}H372" stroke="#362b21" fill="none"/><circle cx="{left}" cy="{top}" r="3" fill="#362b21"/><text x="385" y="{baseline+6}">{name}</text>'
    return figure(drawing,'双籽咖啡果剖面示意。两粒种子各有一层内果皮。',290)


def extraction():
    drawing = '<path d="M88 30V209H530M163 209V67H458V209M88 67H163M88 174H458" fill="none" stroke="#867556" stroke-dasharray="4 4"/>'
    drawing += '<text x="15" y="26">浓度</text><text x="15" y="73">1.5%</text><text x="15" y="180">1.2%</text><text x="144" y="232">16%</text><text x="440" y="232">20%</text><text x="243" y="243">入杯萃取率</text>'
    for label, left, top in [('甲',458,67),('乙',458,174),('丙',163,67)]:
        drawing += f'<circle cx="{left}" cy="{top}" r="8" fill="#9e3a20"/><text x="{left+14}" y="{top-7}">{label}</text>'
    return figure(drawing,'从甲到乙只加水。甲与丙浓度相同，萃取率不同。')


def cash():
    drawing = '<path d="M15 180H545" stroke="#716451"/>'
    balance = 0
    for index, (label, amount) in enumerate([('期初',30000),('周一付租',-15000),('周三补货',-8000),('周五尾款',-10000),('周六回款',12000)]):
        balance += amount
        left = 60+index*110
        top = 180-balance/210
        color = '#a3381f' if balance < 0 else '#326450'
        drawing += f'<rect x="{left-31}" y="{min(top,180)}" width="62" height="{abs(top-180)}" fill="{color}"/><text text-anchor="middle" x="{left}" y="{top-8 if balance>=0 else top+19}">{balance:,}</text><text x="{left}" y="243" text-anchor="middle">{label}</text>'
    return figure(drawing,'开业首周的资金余额（元，假设不融资）。负值表示当天的资金缺口。')


def diagrams(key):
    if key == 'tea':
        return bars([('第一杯',[45,15]),('第二杯',[30,30]),('第三杯',[15,45])],['奶茶','黑咖啡'],'鸳鸯试配，每杯 60 克。')
    if key == 'fruit':
        return fruit()
    if key == 'tds':
        return extraction()
    if key == 'milk':
        return bars([('甲杯',[18,72]),('乙杯',[18,108]),('甲取走 9 克',[16.2,64.8]),('甲补奶后',[16.2,97.2])],['浓缩液','牛奶'],'按质量对照（克）。第三行先混匀再取样。')
    if key == 'bags':
        return bars([('120 千克',[100,18,2])],['可售熟豆 100','失重 18','留样调试 2'],'教学示例，单位为千克。可售量折合 400 包。')
    if key == 'cash':
        return cash()
    if key == 'map':
        return geography()
    if key == 'roast':
        return plot([(0,90.09),(61,151.55),(121,170.70),(182,184.23),(243,194.77),(303,200.76),(336,204.45),(363,207.92),(395,210.52),(461,215.52)],500,80,240,'摄氏度','本章样本烘焙曲线')
    if key == 'pour':
        return plot([(0,0),(10,45),(40,45),(60,140),(80,140),(100,240)],100,0,240,'克','十五克粉的累计注水量')
    if key == 'wheel':
        return wheel()
    raise ValueError(key)
