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
        (15, '15 克粉用 225 克水。咖啡粉会吸住一部分水，壶里接到的咖啡液通常不到 225 克。'),
        (16, '第九章用 15 克粉，分三段注到 45、140 和 240 克。每次读的都是累计量，段与段之间不归零。'),
        (17, '25 克粉用 425 克水。换大剂量时先看滤杯容量，粉床加深，滤完的时间也可能改变。')
    ]:
        add(f'手冲粉水比 1∶{ratio}',
            f'总注水量 ＝ 粉重 × {ratio}。放好分享壶、滤杯和咖啡粉，按秤的去皮键。整套器具留在秤上，棕色表示累计注水量。' + example,
            [(f'{dose} 克粉', [dose * ratio], f'注水 {dose * ratio} 克') for dose in doses])

    add('分段手冲，最后还要注多少水',
        '图中每杯用粉 15 克，前两段共注水 140 克（棕色）。要冲到 240 克，末段再注 100 克（橙色）。若秤上已经是 145 克，就从 240 克里减去 145 克，只补 95 克。',
        [(f'总量 {total} 克', [140, total - 140], f'再注 {total - 140} 克') for total in (195, 210, 225, 240, 255, 270)])

    add('意式浓缩，按液重停杯',
        '每杯用粉 18 克。先放空杯去皮，再接咖啡。图中的比例是粉重与杯中液重之比，棕色只画出液量。第十章对照的三杯分别是 27、36 和 45 克。',
        [(f'1∶{weight / 18:g}', [weight], f'出液 {weight:g} 克') for weight in (27, 31.5, 36, 40.5, 45, 49.5)])

    add('美式咖啡，浓缩加水',
        '棕色是 36 克意式浓缩，橙色是另加的水。想用一杯浓缩做六份对照，可以把浓缩搅匀，每杯分 6 克，再把图下注水量各除以 6。',
        [(f'共 {36 + water} 克', [36, water], f'加水 {water} 克') for water in (36, 54, 72, 90, 108, 144)])

    add('奶咖，称杯中实际加入的奶',
        '棕色是 36 克意式浓缩，橙色是实际倒进杯里的奶。打奶时混进的空气会使体积增大，两杯同样重的奶咖，液面未必一样高。',
        [(f'奶液 {milk} 克', [36, milk], f'共 {milk + 36} 克') for milk in (36, 72, 108, 144, 180, 216)])

    add('冷萃原液，兑水后还剩几成浓度',
        '每杯取 100 克冷萃原液（棕色），再加冷水（橙色）。第十一章试了不加水、加 50 克和加 100 克三种喝法。加 50 克水后，原液占总质量的 100 ÷ 150，所以浓度是原来的三分之二。',
        [(f'加水 {water} 克', [100, water], f'原浓度的 {10000 / (100 + water):.1f}%') for water in (0, 25, 50, 75, 100, 150)])

    add('冲好再兑水，浓度怎样变',
        '每杯起初有 200 克咖啡液（棕色），浓度 1.50%，含 3 克溶解物。加水（橙色）后，浓度 ＝ 3 克 ÷ 杯中总质量。忽略水里的矿物质，入杯溶解物的质量和入杯萃取率都不变。',
        [(f'加水 {water} 克', [200, water], f'浓度 {300 / (200 + water):.2f}%') for water in (0, 10, 25, 40, 50, 100)])

    add('三种咖啡液的拼配',
        '接着<a href="#blend">第五章的拼配练习</a>，棕、橙、绿依次代表甲、乙、丙三种冲好的咖啡液，每杯共 90 克。图下按甲、乙、丙的顺序列出克数。先尝等量混合的一杯，再试着增加其中一种，比较香气和口感。',
        [(f'样品 {index}', parts, ' / '.join(map(str, parts)) + ' 克')
         for index, parts in enumerate([(30, 30, 30), (45, 15, 30), (45, 30, 15), (30, 45, 15), (15, 45, 30), (15, 30, 45)], 1)])

    add('烘焙失重，生豆换算熟豆',
        '每锅从 1 000 克生豆算起。棕色是冷却后称得的熟豆，橙色是损失的质量，包括水、逸出的气体和脱落的银皮。失重 14.4%，就是少了 144 克，剩下 856 克。',
        [(f'失重 {loss / 10:g}%', [1000 - loss, loss], f'熟豆 {1000 - loss} 克') for loss in (120, 144, 150, 160, 175, 190)])

    add('一袋熟豆能冲几次',
        '每袋 250 克。棕色表示够分成整份的豆子，橙色表示不足一份的余豆。每次用 18 克，13 次用去 234 克，还剩 16 克。实际备豆时另算试磨和磨豆机里的残留。',
        [(f'每份 {dose} 克', [250 - 250 % dose, 250 % dose], f'{250 // dose} 份，余 {250 % dose} 克') for dose in doses])

    links = ''.join(f'<a href="#appendix-C-{index}">C.{index}　{title}</a>' for index, title in enumerate(titles, 1))
    return ('<h2>咖啡配比速查图</h2>'
            '<p>手冲看注入的水，意式浓缩看接到的咖啡液。两种配方都写成 1∶几，秤上称的却不是同一样东西。</p>'
            '<p>同一组内，色块高度与质量成正比。换组后刻度重新计算。杯形只用来比较克数，不表示体积或实际分层。兑水算例忽略水中矿物质。</p>'
            f'<div class="quick-links">{links}</div>' + ''.join(pages))
