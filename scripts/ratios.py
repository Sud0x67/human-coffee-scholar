def card(label, amounts, maximum, note):
    layers = ''
    bottom = 120
    for value, color in zip(amounts, ['#753927','#cf9353','#649784']):
        height = value * 102 / maximum
        bottom -= height
        layers += f'<rect x="42" y="{bottom}" width="86" height="{height}" fill="{color}"/>'
    description = '、'.join(f'{value:g} 克' for value in amounts)
    return f'''<figure><svg viewBox="0 0 170 170" role="img" aria-label="{label}，{description}">
    <path d="M130 40Q183 52 130 92" fill="none" stroke="#173f32" stroke-width="4"/>
    {layers}<path d="M40 12V122H130V12" fill="none" stroke="#173f32" stroke-width="3"/>
    <path d="M40 36h12M40 64h12M40 92h12" stroke="#fbf7ee" stroke-width="2"/>
    <text x="85" y="151" text-anchor="middle" font-size="17" fill="#173f32">{label}</text></svg>
    <figcaption>{note}</figcaption></figure>'''


def spread(title, explanation, rows):
    maximum = max(sum(values) for label, values, note in rows)
    images = ''.join(card(label,values,maximum,note) for label,values,note in rows)
    return f'<section class="folio"><h3>{title}</h3><p>{explanation}</p><div class="ratios">{images}</div></section>'


def guide():
    pages = []
    titles = []

    def add(title, explanation, rows):
        titles.append(title)
        pages.append(spread(f'C.{len(titles)}　{title}', explanation, rows))

    doses = [10, 12, 15, 18, 20, 25]
    for ratio, example in [
        (15, '15 克粉配 225 克水。冲完后有些水留在湿粉里，壶里的咖啡液通常不到 225 克。'),
        (16, '第九章的配方用 15 克粉。每段注完，秤上的读数依次为 45、140、240 克，三段之间不归零。'),
        (17, '25 克粉配 425 克水。增加粉量前，先看滤杯能否装得下。粉层变厚，过滤时间也可能改变。')
    ]:
        add(f'手冲粉水比 1∶{ratio}',
            f'棕色表示总注水量，等于粉重 × {ratio}。' + example,
            [(f'{dose} 克粉', [dose * ratio], f'注水 {dose * ratio} 克') for dose in doses])

    add('分段手冲的剩余注水量',
        '图中每杯用 15 克粉，前两段共注水 140 克（棕色）。用目标总量减去秤上的读数，就是末段还要注的水量（橙色）。例如总量定为 240 克，秤上显示 140 克，再注 100 克；若已注到 145 克，就只补 95 克。',
        [(f'总量 {total} 克', [140, total - 140], f'再注 {total - 140} 克') for total in (195, 210, 225, 240, 255, 270)])

    add('意式浓缩的粉液比',
        '每杯用 18 克粉。接咖啡前，先把空杯放在秤上归零。棕色表示杯中咖啡液的净重。要做一杯粉液比为 1∶2 的浓缩，接到 36 克就停。',
        [(f'1∶{weight / 18:g}', [weight], f'出液 {weight:g} 克') for weight in (27, 31.5, 36, 40.5, 45, 49.5)])

    add('美式咖啡的加水量',
        '图中每杯用 36 克浓缩（棕色），橙色表示另加的水。想用一份浓缩试遍六种配比，可以把 36 克浓缩搅匀，分成六杯，每杯 6 克。各杯的加水量也取图示的六分之一。',
        [(f'共 {36 + water} 克', [36, water], f'加水 {water} 克') for water in (36, 54, 72, 90, 108, 144)])

    add('牛奶咖啡的加奶量',
        '每杯用 36 克浓缩（棕色），橙色表示倒进杯里的牛奶。打奶时混入空气，牛奶的体积随之增大。要知道加了多少克奶，得用秤称。',
        [(f'奶液 {milk} 克', [36, milk], f'共 {milk + 36} 克') for milk in (36, 72, 108, 144, 180, 216)])

    add('冷萃原液的稀释比例',
        '每杯取 100 克冷萃原液（棕色），兑入不同分量的冷水（橙色）。加 50 克水，浓度降到原来的三分之二；加 100 克水，浓度减半。',
        [(f'加水 {water} 克', [100, water], f'原浓度的 {10000 / (100 + water):.1f}%') for water in (0, 25, 50, 75, 100, 150)])

    add('咖啡液稀释后的浓度',
        '每杯有 200 克咖啡液（棕色），浓度为 1.50%，含 3 克溶解物。兑水（橙色）后，溶解物仍是 3 克，入杯萃取率不变。用 3 克除以兑水后的总质量，就得到新的浓度。',
        [(f'加水 {water} 克', [200, water], f'浓度 {300 / (200 + water):.2f}%') for water in (0, 10, 25, 40, 50, 100)])

    add('三种咖啡液的拼配',
        '<a href="#blend">第五章的拼配练习</a>用三种冲好的咖啡液。甲、乙、丙分别用棕、橙、绿表示，图下的克数也按这个顺序排列。每杯共 90 克。先尝样品 1（三种咖啡液各 30 克），再比较其余五杯的香气和口感。',
        [(f'样品 {index}', parts, ' / '.join(map(str, parts)) + ' 克')
         for index, parts in enumerate([(30, 30, 30), (45, 15, 30), (45, 30, 15), (30, 45, 15), (15, 45, 30), (15, 30, 45)], 1)])

    add('烘焙失重与熟豆重量',
        '每锅用 1 000 克生豆。棕色表示冷却后的熟豆重量，橙色表示失重，其中包括蒸发的水、逸出的气体和脱落的银皮。失重率为 14.4% 时，一锅少了 144 克，得到 856 克熟豆。',
        [(f'失重 {loss / 10:g}%', [1000 - loss, loss], f'熟豆 {1000 - loss} 克') for loss in (120, 144, 150, 160, 175, 190)])

    add('一袋熟豆能冲几次',
        '每袋 250 克。按每次 18 克算，能冲 13 次，用掉 234 克（棕色），还剩 16 克（橙色）。试磨用掉的豆子和磨豆机里的残粉另计。',
        [(f'每份 {dose} 克', [250 - 250 % dose, 250 % dose], f'{250 // dose} 份，余 {250 % dose} 克') for dose in doses])

    links = ''.join(f'<a href="#appendix-C-{index}">C.{index}　{title}</a>' for index, title in enumerate(titles, 1))
    return ('<h2>咖啡配比速查图</h2>'
            '<table><thead><tr><th>配方</th><th>比较对象</th><th>示例</th></tr></thead>'
            '<tbody><tr><td>手冲粉水比</td><td>粉重∶总注水量</td><td>15 克粉，240 克水（1∶16）</td></tr>'
            '<tr><td>意式粉液比</td><td>粉重∶出液量</td><td>18 克粉，36 克咖啡液（1∶2）</td></tr></tbody></table>'
            '<p>手冲时，把分享壶、滤杯和咖啡粉一起放在秤上归零。整套器具留在秤上，读数就是累计注水量。</p>'
            '<p>色块高度表示质量，不表示体积或实际分层。各组刻度不同，只在同组内比较。计算稀释浓度时忽略水中的矿物质。</p>'
            f'<div class="quick-links">{links}</div>' + ''.join(pages))
