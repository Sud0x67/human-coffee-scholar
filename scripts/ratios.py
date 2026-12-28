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
        (15, '15 克粉用 225 克水。咖啡粉会吸住一部分水，壶里的咖啡液通常不足 225 克。'),
        (16, '第九章的配方用粉 15 克。三段注水结束时，秤上依次显示 45、140 和 240 克，中途不归零。'),
        (17, '25 克粉用 425 克水。增加粉量前，先看滤杯能否装得下。粉层加深，过滤时间也可能改变。')
    ]:
        add(f'手冲粉水比 1∶{ratio}',
            f'棕色表示总注水量，等于粉重 × {ratio}。' + example,
            [(f'{dose} 克粉', [dose * ratio], f'注水 {dose * ratio} 克') for dose in doses])

    add('分段手冲的剩余注水量',
        '每杯用粉 15 克，前两段共注水 140 克（棕色）。末段注水量（橙色）等于目标总量减去秤上的读数。目标是 240 克，秤上已有 140 克，就再注 100 克；若已有 145 克，只需再注 95 克。',
        [(f'总量 {total} 克', [140, total - 140], f'再注 {total - 140} 克') for total in (195, 210, 225, 240, 255, 270)])

    add('意式浓缩的粉液比',
        '每杯用粉 18 克。把空杯放在秤上归零，再接咖啡。棕色表示杯中咖啡液的净重。粉液比为 1∶2 时，出液量为 36 克。',
        [(f'1∶{weight / 18:g}', [weight], f'出液 {weight:g} 克') for weight in (27, 31.5, 36, 40.5, 45, 49.5)])

    add('美式咖啡的加水量',
        '每杯含 36 克意式浓缩（棕色），橙色表示另加的水。做小份对照时，把 36 克浓缩搅匀，分给六杯，每杯 6 克。各杯的加水量也减至图中标注的六分之一。',
        [(f'共 {36 + water} 克', [36, water], f'加水 {water} 克') for water in (36, 54, 72, 90, 108, 144)])

    add('牛奶咖啡的加奶量',
        '棕色表示 36 克意式浓缩，橙色表示倒进杯里的牛奶。打奶时混入的空气会让牛奶体积增大，所以要称重量，不能只看液面高低。',
        [(f'奶液 {milk} 克', [36, milk], f'共 {milk + 36} 克') for milk in (36, 72, 108, 144, 180, 216)])

    add('冷萃原液的稀释比例',
        '每杯取 100 克冷萃原液（棕色），橙色表示另加的冷水。加 50 克水后，浓度为原来的三分之二；加 100 克水后，浓度为原来的一半。',
        [(f'加水 {water} 克', [100, water], f'原浓度的 {10000 / (100 + water):.1f}%') for water in (0, 25, 50, 75, 100, 150)])

    add('咖啡液稀释后的浓度',
        '每杯有 200 克咖啡液（棕色），浓度为 1.50%，含 3 克溶解物。兑水（橙色）后，用 3 克除以杯中咖啡液的总质量，就得到稀释后的浓度。忽略水中矿物质，入杯萃取率不变。',
        [(f'加水 {water} 克', [200, water], f'浓度 {300 / (200 + water):.2f}%') for water in (0, 10, 25, 40, 50, 100)])

    add('三种咖啡液的拼配',
        '<a href="#blend">第五章的拼配练习</a>用三种冲好的咖啡液。棕、橙、绿依次表示甲、乙、丙，图下的克数也按这个顺序排列。每杯共 90 克。先尝三种各占 30 克的样品，再比较其余五杯的香气和口感。',
        [(f'样品 {index}', parts, ' / '.join(map(str, parts)) + ' 克')
         for index, parts in enumerate([(30, 30, 30), (45, 15, 30), (45, 30, 15), (30, 45, 15), (15, 45, 30), (15, 30, 45)], 1)])

    add('烘焙失重与熟豆重量',
        '每锅用 1 000 克生豆。棕色表示冷却后的熟豆重量，橙色表示失重，其中包括蒸发的水、逸出的气体和脱落的银皮。失重率为 14.4% 时，一锅少了 144 克，得到 856 克熟豆。',
        [(f'失重 {loss / 10:g}%', [1000 - loss, loss], f'熟豆 {1000 - loss} 克') for loss in (120, 144, 150, 160, 175, 190)])

    add('一袋熟豆能冲几次',
        '每袋 250 克。每次用 18 克，可以冲 13 次，共用 234 克（棕色），余下 16 克（橙色）。备豆时还要算上试磨用的豆子和留在磨豆机里的咖啡粉。',
        [(f'每份 {dose} 克', [250 - 250 % dose, 250 % dose], f'{250 // dose} 份，余 {250 % dose} 克') for dose in doses])

    links = ''.join(f'<a href="#appendix-C-{index}">C.{index}　{title}</a>' for index, title in enumerate(titles, 1))
    return ('<h2>咖啡配比速查图</h2>'
            '<table><thead><tr><th>配方</th><th>比较对象</th><th>示例</th></tr></thead>'
            '<tbody><tr><td>手冲粉水比</td><td>粉重∶总注水量</td><td>15 克粉，240 克水（1∶16）</td></tr>'
            '<tr><td>意式粉液比</td><td>粉重∶出液量</td><td>18 克粉，36 克咖啡液（1∶2）</td></tr></tbody></table>'
            '<p>手冲时，把分享壶、滤杯和咖啡粉一起放在秤上归零。整套器具留在秤上，读数就是累计注水量。</p>'
            '<p>色块高度表示质量，不表示体积或实际分层。各组刻度不同，只在同组内比较。兑水时忽略水中的矿物质。</p>'
            f'<div class="quick-links">{links}</div>' + ''.join(pages))
