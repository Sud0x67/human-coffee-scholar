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
    for name,longitude,latitude,dx,dy in [('安提瓜',-90.7,14.6,-26,-13),('韦拉',-75.5,2.5,12,-4),('米纳斯吉拉斯',-45,-20,-34,25),('卢旺达',30,-2,-58,26),('肯尼亚',37,0,13,20),('耶加雪菲',38,6,10,-12),('苏门答腊',101,-1,-26,34),('孟连',99.6,22.3,-24,-12)]:
        left,top = 245+longitude*2.2,165-latitude*4.4
        drawing += f'<circle cx="{left}" cy="{top}" r="5" fill="#a73d22"/><text x="{left+dx}" y="{top+dy}">{name}</text>'
    return figure(drawing,'咖啡产地经纬示意图。负值指西经，位置取区域内代表点，南北比例放大两倍，不表示种植范围。',302)


def wheel():
    import math
    drawing = ''
    for index, (family, example, color) in enumerate([('果香','桃子','#b95233'),('花香','茉莉','#82506b'),('香料','肉桂','#805238'),('烘烤','吐司','#b16b21'),('坚果','杏仁','#556339'),('甜香','焦糖','#1d6056')]):
        angle = index*math.pi/3
        start, end = angle-math.pi/6,angle+math.pi/6
        drawing += f'<path d="M280 175L{280+117*math.cos(start)} {175+117*math.sin(start)} A117 117 0 0 1 {280+117*math.cos(end)} {175+117*math.sin(end)}Z" fill="{color}" stroke="#f4eddb" stroke-width="3"/>'
        for radius, text, ink in [(80,family,'white'),(153,example,'#123e2e')]:
            drawing += f'<text text-anchor="middle" x="{280+radius*math.cos(angle)}" y="{181+radius*math.sin(angle)}" fill="{ink}">{text}</text>'
    return figure(drawing,'厨房香气练习图。沿着色块向外找实物，反方向练习归类。自编六组，非标准风味轮。',350)


def diagrams(chapter):
    if chapter == 5:
        return geography()
    if chapter == 7:
        return plot([(0,90.09),(61,151.55),(121,170.70),(182,184.23),(243,194.77),(303,200.76),(336,204.45),(363,207.92),(395,210.52),(461,215.52)],500,80,240,'摄氏度','本章样本烘焙曲线')
    if chapter == 9:
        return plot([(0,0),(10,45),(40,45),(60,140),(80,140),(100,240)],100,0,240,'克','十五克粉的累计注水量')
    if chapter == 12:
        return wheel()
    return ''
