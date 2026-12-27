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
    pages = ['<h2>咖啡配比速查图</h2><p>以下十二组图供选定起点和换算用量。每组内的高度按质量等比绘制，每换一组重新定标。色块只用来区分原料，不代表饮品的实际分层。图中不估计泡沫、冰块和体积，克数以秤为准。</p><p>每页挑一幅最接近你平日用量的图，抄在纸上，旁边留出同样大的空位。冲完后再画一次，标上真正称到的数。两张图最不同的那一处，常常就是下一回值得看的地方。</p>']
    doses = [10,12,15,18,20,25]
    for ratio,action in [(15,'若冲完觉得太重，先取一小份试着兑一点水，别急着动磨豆机。'),(16,'十五克那一杯可以直接对照第九章。若分两人喝，别忘了粉床会留住一部分水。'),(17,'大剂量先量滤杯和分享壶的余量。换小滤杯时，分两次冲比硬塞进一杯容易记录。')]:
        pages.append(spread(f'滤泡 · 一份粉，{ratio} 份水','棕色只画总注水量。粉量乘以目标倍数，得到最后一段注水结束时的秤重，前提是加粉后去皮且整套器具一直留在秤上。'+action,[(f'{dose} 克粉',[dose*ratio],f'注水 {dose*ratio} 克') for dose in doses]))
    pages.append(spread('手冲 · 一次停水之后','同样用十五克粉。棕色是到第二段结束已注入的 140 克，橙色是最后还要补的水。若实际提前多注了五克，末段就从图下方的数减去五克。',[(f'总量 {total} 克',[140,total-140],f'再注 {total-140} 克') for total in (195,210,225,240,255,270)]))
    pages.append(spread('浓缩 · 按液重停杯','固定十八克粉，棕色画进杯的净液重。左上、上中和右上对应第十章的短、中、长杯。下排是用于寻找两次试冲之间位置的细调。请先选适合粉碗的剂量。',[(f'1 ∶ {weight/18:g}',[weight],f'出液 {weight:g} 克') for weight in (27,36,45,31.5,40.5,49.5)]))
    pages.append(spread('黑咖啡 · 让浓缩遇见水','每杯先称三十六克浓缩，再按橙色补水。做对照时可以把所有质量除以六，用同一份浓缩分样。入口温度也会改变，给每只杯子标温度比猜稀释后的味道更可靠。',[(f'共 {36+water} 克',[36,water],f'加水 {water} 克') for water in (36,54,72,90,108,144)]))
    pages.append(spread('奶咖 · 留出泡沫的位置','棕色固定三十六克浓缩，橙色计入实际倒进杯里的奶。秤可以告诉你加了多少奶，却看不出打进多少空气。用同一只杯子时，先画好希望到达的液面线。',[(f'奶液 {milk} 克',[36,milk],f'共 {milk+36} 克') for milk in (36,72,108,144,180,216)]))
    pages.append(spread('冷萃 · 从原液倒推','棕色均为一百三十克同批原液，橙色为冷水。忽略水中矿物贡献，用原液质量除以总质量，可估计新浓度是原来的几成。第十一章用每份一百克原液练习，可对照不兑水、兑半份和兑一份的三种比例。',[(f'兑水 {water:g} 克',[130,water],f'原浓度的 {13000/(130+water):.1f}%') for water in (0,32.5,65,97.5,130,195)]))
    pages.append(spread('先冲后兑 · 看溶解物','六个独立算例。棕色都代表两百克浓度为百分之一点五的黑咖啡，含三克溶解物。橙色只加水，下面的百分数是三克除以合计液重。它和萃取率的区别见第八章。',[(f'加水 {water} 克',[200,water],f'浓度 {300/(200+water):.2f}%') for water in (0,10,25,40,50,100)]))
    pages.append(spread('三支咖啡 · 交换十五克','棕、橙、绿依次代表甲、乙、丙三种咖啡液，单位为克。每杯共 90 克。先尝三种原液，再按图混合。若把熟豆按同样比例混在一起研磨、冲煮，味道未必相同。',[(name,parts,' / '.join(map(str,parts))) for name,parts in zip('松杉柏桦槐榆',[(30,30,30),(45,15,30),(45,30,15),(30,45,15),(15,45,30),(15,30,45)])]))
    pages.append(spread('烘焙 · 一公斤的去向','每一幅的起点都是一千克生豆，棕色是冷却后留下的熟豆，橙色是失去的质量。第二幅对应第七章。失重包括水和其他逸出物，颜色不代表烘焙度。',[(f'失重 {loss/10:g}%',[1000-loss,loss],f'熟豆 {1000-loss} 克') for loss in (120,144,150,160,175,190)]))
    pages.append(spread('备豆 · 一袋能冲多少次','假设有一袋二百五十克的熟豆。棕色是可以按指定剂量分完的总量，橙色是余豆。这里只算整份，不扣磨豆机残留和试磨。最后几克可以留作闻干香的样本。',[(f'每份 {dose} 克',[250-250%dose,250%dose],f'{250//dose} 份，余 {250%dose} 克') for dose in doses]))
    return ''.join(pages)
