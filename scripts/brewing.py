from math import cos, pi, sin
from random import Random

from botanical import plate
from roasting import PINE, RUST, box, label, stroke


WATER = '#c2dedb'
BLUE = '#23605d'
AMBER = '#b8783b'
COFFEE = '#6b3824'
INK = '#866646'


def figure(number, height, art, note):
    name = f'brew{number}'
    definitions = (f'<defs><marker id="{name}-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
                   f'<path d="M0 0L6 3L0 6Z" fill="{RUST}"/></marker></defs>')
    return plate(name, number, height, definitions + art, note, chapter=8)


def arrow(path):
    return stroke(path, RUST, 2.4, True)


def shape(path, colour, edge=INK):
    return f'<path d="{path}" fill="{colour}" stroke="{edge}" stroke-width="1.6"/>'


def circle(left, top, radius, colour, edge='none'):
    return f'<circle cx="{left}" cy="{top}" r="{radius}" fill="{colour}" stroke="{edge}"/>'


def grit(left, top, width, height, size, seed=8):
    random = Random(seed)
    art = ''
    for row in range(int(height/size)):
        for column in range(int(width/size)):
            center = left+(column+random.uniform(.39, .61))*size
            middle = top+(row+random.uniform(.39, .61))*size
            radius = size*random.uniform(.22, .47)
            points = [f'{center+radius*cos(angle):.1f} {middle+radius*sin(angle):.1f}'
                      for angle in [index*pi/3+random.uniform(-.3,.3) for index in range(6)]]
            art += shape('M'+'L'.join(points)+'Z', random.choice([COFFEE, AMBER, '#90532f']), '#754025')
    return art


def vessel(left, top, colour, depth=70, scale=1):
    return (f'<g transform="translate({left} {top}) scale({scale})">'
            + shape(f'M-56 {-depth}H56L50 0H-50Z', colour, 'none')
            + stroke('M-60 -108L-51 0H51L60 -108M-67 1H67', PINE, 3)
            + stroke('M-43 -80l4 58', '#fff7e3', 3) + '</g>')


def roadmap():
    groups = [('一　咖啡是怎样被萃取的', ['一杯咖啡里有什么', '水如何带走风味物质', '浸泡、滴滤与加压']),
              ('二　理解浓度与萃取率', ['浓度与萃取率', '咖啡冲煮控制图', '测量一杯咖啡']),
              ('三　影响萃取的变量', ['研磨与粒径分布', '水流与萃取均匀性', '冲咖啡的水', '水温、时间与扰动', '萃取与风味'])]
    top = 12
    count = 0
    art = ''
    for index, (heading, topics) in enumerate(groups):
        art += label(280, top+31, heading, 25)
        center = top+52+len(topics)*30
        art += vessel(80, center+42, [WATER, '#deb17d', COFFEE][index], 76, .76)
        art += stroke(f'M132 {center}h20M152 {top+82}v{(len(topics)-1)*60}', INK)
        for offset, topic in enumerate(topics):
            count += 1
            row = top+56+offset*60
            art += stroke(f'M152 {row+26}h24', INK)
            art += (f'<a href="#chapter8-{count}" aria-label="8.{count} {topic}">'
                    + box(176, row, 354, 52, ['#e1efea','#faf9ea','#f7e4c7'][index])
                    + label(219, row+34, f'8.{count}', 22, RUST)
                    + label(267, row+34, topic, 22, PINE, 'start') + '</a>')
        top += 71+60*len(topics)
    return ('<figure id="brew-map"><svg role="group" aria-label="第八章阅读导图" viewBox="0 0 560 888">'
            '<rect width="560" height="888" fill="#f6efdd"/>' + art
            + '</svg><figcaption>第八章阅读导图　水带走了什么，怎样测量，哪些条件会改变结果。</figcaption></figure>')


def liquid():
    art = circle(152, 153, 124, '#e8c596', INK) + circle(152, 153, 116, '#f4d8aa', AMBER)
    for index in range(73):
        angle = index*2.4
        radius = 106*(index/73)**.5
        art += circle(152+radius*cos(angle), 153+radius*sin(angle), 2.6, COFFEE)
    for left, top, radius in [(92,108,15),(149,156,22),(194,90,11),(211,189,9)]:
        art += circle(left, top, radius, '#efb43b', INK) + circle(left-3, top-4, 3,'#fffbed')
    art += grit(97, 202, 93, 33, 23)
    for top, name, note, path in [(66,'溶解物','有机酸、咖啡因等','M213 105L289 58H320'),
                                  (151,'乳化油滴','分散在水中的油脂','M149 156L320 145'),
                                  (233,'悬浮颗粒','穿过滤网的细粉','M161 215L320 225')]:
        art += stroke(path, PINE, 1.5) + label(417, top, name, 23) + label(417, top+31, note, 19, RUST)
    return figure(1, 308, art, '咖啡液局部示意。为便于分辨，分子、油滴和细粉不按同一比例绘制。')


def lipids():
    art = label(280, 40, '纸滤冲煮后回收的油脂', 23)
    left = 30
    for share, colour in [(90.2, COFFEE),(9.4, AMBER),(.4, BLUE)]:
        width = share*5
        art += f'<rect x="{left}" y="76" width="{width}" height="44" fill="{colour}"/>'
        left += width
    for position, title, end in [(146,'咖啡渣　约 90%',146),(350,'滤纸　9.4%',501),(446,'咖啡液　0.4%',529)]:
        top = 222 if position == 446 else 166
        art += stroke(f'M{end} 121V{top-29}H{position}', INK, 1.4) + label(position, top, title)
    return figure(2, 246, art, '按试验回收的油脂总量计算。最右端的细绿线代表滤入杯中的油脂。')


def particle():
    outline = 'M55 90L100 43L209 30L303 73L279 117L321 170L262 250L170 263L66 220L39 145Z'
    art = shape(outline, '#b57c4c') + shape(outline,'url(#grain)')
    for left, top in [(115,94),(177,76),(233,96),(198,159),(138,143),(112,197),(180,217),(245,199),(68,151)]:
        art += circle(left, top, 21, '#f2d1a1', INK)
    path = 'M301 83L267 113L251 141L198 159L168 129L138 143'
    art += stroke(path, WATER, 16) + arrow('M141 143L168 129L198 159L251 141L267 113L302 85')
    for index in range(14):
        art += circle(132+index*4, 142+8*sin(index), 2.6, COFFEE)
    art += stroke('M284 77H365M251 141L343 161H365M150 188L333 236H365', PINE, 1.5)
    for top, title in [(85,'颗粒断面'),(169,'充水的孔隙'),(244,'内部组织')]:
        art += label(445, top, title, 22)
    return figure(3, 291, art, '咖啡颗粒剖面。箭头表示一种溶解物沿孔隙扩散的净方向，不代表水流。')


def exchange():
    art = ''
    random = Random(41)
    for index, title in enumerate(['浓液聚在表面', '水流带走浓液']):
        left = 25+index*266
        art += box(left, 28, 242, 179, WATER)
        art += grit(left+3, 145, 236, 60, 23)
        for _ in range(42):
            across = left+random.uniform(11,231)
            top = random.uniform(43 if index else 103,140)
            art += circle(across, top, 3, COFFEE)
        if index:
            art += arrow(f'M{left+17} 58H{left+223}') + arrow(f'M{left+49} 117H{left+202}')
        art += label(left+121, 247, title)
    return figure(4, 273, art, '同一处颗粒表面的两种情形。棕点代表已经溶入水中的物质。')


def methods():
    art = vessel(92, 191, '#d1a273', 92, 1.12) + grit(39,104,110,89,15)
    art += shape('M206 57H354L291 177H269Z', WATER)
    art += shape('M231 105H329L291 177H269Z', AMBER)
    art += shape('M400 85H530V169H400Z', '#9a5836')
    art += stroke('M394 79H536M394 174H536', PINE, 4)
    for left in [280,465]:
        art += arrow(f'M{left} 20V93') + arrow(f'M{left} 152V207')
    for left, name, note in [(92,'浸泡','法压壶'),(280,'重力滴滤','手冲滤杯'),(465,'加压渗滤','意式浓缩')]:
        art += label(left, 249, name, 23) + label(left, 282, note, 20, RUST)
    return figure(5, 309, art, '三种典型冲法。箭头表示水穿过粉层的方向。')


def denominators():
    art = box(131, 18, 298, 55, '#f1d1a7') + label(280, 54, '入杯溶解物质量', 23)
    for left, base, result in [(144,'咖啡液质量','浓度 TDS'),(416,'冲煮前粉重','入杯萃取率 EY')]:
        art += stroke(f'M280 73V93H{left}V123', INK) + circle(left, 111, 18, '#f6efdd') + label(left, 120, '÷', 29, RUST)
        art += box(left-118, 130, 236, 56) + label(left, 167, base, 22)
        art += arrow(f'M{left} 187V219') + label(left, 252, result, 22)
    return figure(6, 277, art, '同一份入杯溶解物，两个分母。两边的比值都用百分数表示。')


def recovery():
    art = label(280, 35, '22 克咖啡粉 · 目标注水量约 374 克', 22)
    art += shape('M50 57H242L166 136H126Z', '#a2673c') + grit(98,67,96,36,16)
    art += arrow('M146 137V167') + stroke('M190 90H414V170', PINE, 2)
    art += circle(190,90,6,WATER)
    for left, name, detail, result in [(146, '壶中咖啡液', '322.3 克 × 1.42%', '入杯萃取率 20.8%'),
                                      (414, '颗粒间残液', '用末滴浓度 0.59%', '估计残液浓度')]:
        art += box(left-125, 172, 250, 113) + label(left,203,name,22)
        art += label(left,238,detail,20,RUST) + label(left,269,result,20)
    art += stroke('M146 286V303H414V286', PINE, 2)
    art += label(280,337,'计入残液后，估算萃取率为 21.6%',22)
    return figure(7, 356, art, '第一壶 V60。左栏用壶中液重和浓度计算，右栏还需估计残液量。修正值取自 Gagné 的记录。')


def chart():
    def horizontal(percent):
        return 81+(percent-14)*36

    def vertical(strength):
        return 350-(strength-.9)*360

    art = label(31, 32, '浓度 TDS', 20, PINE, 'start')
    art += label(529, 32, '绿色为传统参考区', 19, PINE, 'end')
    width = horizontal(22)-horizontal(18)
    height = vertical(1.15)-vertical(1.35)
    art += f'<rect x="{horizontal(18)}" y="{vertical(1.35)}" width="{width}" height="{height}" fill="#c8dcb9" stroke="#527552"/>'
    for percent in range(14,27,2):
        left = horizontal(percent)
        art += stroke(f'M{left} 62V350', '#c5b99d', 1) + label(left, 380, f'{percent}%', 18)
    for tenth in range(9,18):
        top = vertical(tenth/10)
        art += stroke(f'M81 {top}H513', '#c5b99d', 1) + label(70, top+6, f'{tenth/10:.1f}%', 18, PINE, 'end')
    art += label(297, 414, '入杯萃取率 EY', 21)
    art += arrow(f'M{horizontal(20)} {vertical(1.5)+9}V{vertical(1.2)-10}')
    for name, beverage, solids in [('甲',200,3),('乙',250,3),('丙',160,2.4)]:
        left, top = horizontal(100*solids/15), vertical(100*solids/beverage)
        art += circle(left,top,7,RUST) + label(left+23,top-8,name,22,RUST)
    art += label(373, 176, '加水 50 克', 20, RUST)
    art += label(280, 460, '甲　200 克　　乙　250 克　　丙　160 克', 21)
    return figure(8, 483, art, '滴滤控制图教学算例，省略粉水比斜线。甲、丙各用粉 15 克，乙由甲兑水而成。图下标的是成品液重。')


def optics():
    art = box(25, 19, 510, 91, '#d5a06b') + box(25, 110, 510, 145, WATER)
    art += label(280, 51, '咖啡液') + label(280, 236, '玻璃棱镜')
    art += stroke('M25 110H535', PINE, 2)
    for left in [154,377]:
        art += f'<path d="M{left} 65V211" stroke="#617b77" stroke-dasharray="4 5"/>'
    art += arrow('M101 229L154 110') + arrow('M154 110L189 44')
    art += arrow('M242 157L377 110') + arrow('M377 110L512 157')
    art += label(145, 294, '部分光进入样液') + label(406, 294, '全反射')
    return figure(9, 320, art, '虚线垂直于界面。光线与虚线的夹角为入射角，左侧小于临界角，右侧大于临界角。左图省略反射光。')


def dilute():
    art = ''
    for index, (title, colour, relative) in enumerate([('原液',COFFEE,100),('加水 4 克','#874927',91),('加水 8 克','#a96634',83)]):
        left = 98+index*182
        art += label(left, 41, title) + vessel(left, 182, colour, 79+index*8) + label(left, 227, f'{relative}%', 23)
    return figure(10, 252, art, '各用 40 克原液。百分数表示兑水后的浓度相当于原液的几成，颜色仅作区分。')


def area():
    def cube(left, top, side):
        offset = side*.33
        front = shape(f'M{left} {top}h{side}v{side}h-{side}Z', '#ab6336')
        lid = shape(f'M{left} {top}l{offset} -{offset}h{side}l-{offset} {offset}Z', '#d9a669')
        edge = shape(f'M{left+side} {top}l{offset} -{offset}v{side}l-{offset} {offset}Z', COFFEE)
        return front+lid+edge

    art = cube(51, 90, 111) + arrow('M211 129H280')
    for index in range(8):
        art += cube(298+index%3*80+40*(index//6), 34+index//3*77, 55.5)
    art += label(125, 279, '原来的一块') + label(411, 279, '分成八块')
    return figure(11, 307, art, '几何示意。正方体沿长、宽、高各切一刀，分成八个相等的小立方体。总体积不变，总表面积加倍。')


def burr():
    art = ''
    for offset in [0,280]:
        art += grit(offset+105,16,70,48,21)
    for side in [-1,1]:
        art += f'<g transform="translate(140 0) scale({side} 1)">'
        art += shape('M30 80H115V113H30Z', '#a9ae9d')
        art += shape('M0 149H115V184H0Z', '#858c7c')
        art += arrow('M13 68V131H123')
        art += '</g>'
        art += f'<g transform="translate(420 0) scale({side} 1)">'
        art += shape('M54 72H115V182H96Z','#a9ae9d')
        art += arrow('M35 71L88 205')
        art += '</g>'
    art += shape('M420 67L352 188H488Z','#858c7c')
    art += label(140,238,'平刀 · 径向出粉',22) + label(420,238,'锥刀 · 向下出粉',22)
    return figure(12, 268, art, '两类刀盘的典型剖面。省略刀齿与传动机构，箭头表示碎粒移动方向。')


def size():
    art = stroke('M65 40V237H524')
    art += label(42, 29, '相对体积占比', 19, PINE, 'start')
    art += shape('M65 237C107 233 97 163 149 163S195 224 244 218C326 210 306 54 383 54S448 223 522 237Z', '#eac397')
    art += label(150,135,'细粉峰',20) + label(381,32,'较大颗粒的峰',20)
    art += label(286,276,'粒径从小到大 →',21)
    return figure(13, 300, art, '等宽粒径区间内的双峰分布示意，仅展示形状，不是某台磨豆机的实测曲线。')


def grinds():
    art = ''
    for index, (name, size) in enumerate([('极细 · 土耳其咖啡',5),('细 · 意式浓缩',9),('中等 · 纸滤手冲',16),('较粗 · 法压壶',24)]):
        top = 16+index*78
        art += box(25, top, 230, 67) + grit(33,top+9,216,50,size)
        art += label(393, top+42, name)
    return figure(14, 335, art, '几种常用的研磨起点，仅比较相对粗细。颗粒不按实际尺寸绘制。')


def even():
    art = ''
    for index, (pair, colours) in enumerate([((20,20),('#d9ad75','#d9ad75')),((15,25),('#f2d9a7','#c78955'))]):
        left = 30+index*265
        for side, amount in enumerate(pair):
            across = left+side*118
            art += box(across,29,116,140,colours[side]) + grit(across+9,41,98,59,14)
            art += label(across+58,144,f'{amount}%',24)
        art += label(left+118,214,'平均 20%',23)
    return figure(15, 244, art, '教学算例。每格的干粉质量相同，底色表示局部萃取率，不代表实际豆色。')


def bypass():
    art = ''
    for left in [142,418]:
        art += f'<g transform="translate({left} 10)">'
        art += shape('M-100 38H100L14 168H-14Z', WATER)
        art += shape('M-61 96H61L14 168H-14Z', AMBER)
        art += stroke('M-116 34L-20 184M20 184L116 34', PINE, 3)
        art += vessel(0,265,'#bc8358',66,.68)
        art += arrow('M0 18V208') + '</g>'
    art += arrow('M194 18V78L220 90L155 188V228')
    art += arrow('M539 24V182L445 194V236')
    art += label(142,321,'从滤纸侧面流走') + label(418,321,'直接加进壶里')
    return figure(16, 348, art, '左图的边路绕过了粉层，右图在冲煮后兑水。中央箭头表示穿过咖啡粉的水。')


def water():
    art = ''
    for index, (term, ion, note) in enumerate([('硬度','Ca²⁺　Mg²⁺','主要看钙、镁含量'),
                                            ('碱度','HCO₃⁻ 等','能中和多少酸'),
                                            ('pH','H⁺ 活度','水当前的酸碱性'),
                                            ('水的 TDS','溶解性固体','看不出离子种类')]):
        top = 18+index*71
        art += box(15,top,530,60, '#e3efea' if index%2==0 else '#fffaf0')
        art += label(74,top+38,term,20) + label(211,top+38,ion,20,RUST) + label(423,top+38,note,19)
    return figure(17, 308, art, '饮用水常见指标。碳酸氢根是许多饮用水中碱度的主要来源。')


def buffer():
    art = label(280,48,'HCO₃⁻  +  H⁺  ⇌  H₂CO₃  ⇌  CO₂  +  H₂O',26)
    art += label(280,91,'碳酸氢根接受氢离子，形成碳酸',21)
    art += stroke('M32 122H528','#b79672',1)
    for left, count, note in [(145,2,'碱度较低'),(415,5,'碱度较高')]:
        art += vessel(left,256,WATER,78,.85)
        for index in range(count):
            center = left+(index-(count-1)/2)*18
            art += shape(f'M{center} 143q-13 22 0 22q13 0 0 -22Z',AMBER)
        art += label(left,301,note)
    return figure(18, 326, art, '用同一浓度的酸液，每滴等量，将等体积的水滴定到相同的酸性终点。滴数仅作示意。')


def heat():
    art = shape('M29 100Q29 62 51 59H144Q170 64 162 117Q194 112 216 58L275 42L277 55L230 76Q205 143 161 146L154 195H34Z', '#a9b3a4')
    art += stroke('M27 92Q-9 130 31 164M53 53H146M78 39H116', PINE, 6)
    art += shape('M287 118H503L407 251H383Z', WATER)
    art += shape('M322 166H468L407 251H383Z', AMBER)
    art += stroke('M277 49Q351 39 368 161', BLUE, 5)
    for left, top, title, across, down in [(91,128,'壶内',109,243),(360,118,'落点',451,69),(397,205,'粉层内部',487,274)]:
        art += circle(left, top, 6, RUST) + stroke(f'M{left} {top}L{across} {down-24 if top<down else down+9}', INK)
        art += label(across,down,title)
    return figure(19, 295, art, '同一次注水的三个测温位置。配方里的温度应注明测量位置和时刻。')


def time():
    art = ''
    for index, cutoff in enumerate([120,150]):
        top = 54+index*92
        stop = 54+cutoff*2.5
        art += f'<rect x="54" y="{top}" width="{cutoff*2.5}" height="38" fill="{BLUE}"/>'
        art += f'<rect x="{stop}" y="{top}" width="{504-stop}" height="38" fill="{AMBER}"/>'
        art += label(stop, top-10, f'{cutoff//60}:{cutoff%60:02} 停水',19)
        art += label(192,top+26,'注水阶段',19,'white')
    art += label(55,225,'0:00',20) + label(505,225,'3:00',20)
    art += label(275,225,'赭色 · 停水后滴滤',20,RUST)
    return figure(20, 250, art, '两种用时相同的手冲记录示例，注水阶段包括闷蒸和停顿。')


def fractions():
    art = ''
    for index in range(8):
        left = 49+index*66
        colour = ['#532818','#70381c','#834322','#a25729','#b97238','#cc9057','#dba663','#e3bc83'][index]
        art += vessel(left, 139, colour, 75, .49) + label(left,179,index+1,21)
    art += arrow('M28 56H529') + label(280,36,'每隔 30 秒换一个容器',22)
    art += label(129,226,'前段 · 酸苦更强',20) + label(417,226,'后段 · 甜感更明显',20)
    return figure(21, 252, art, '八段滴滤试验示意。数字是收集顺序，液面与颜色不代表实际体积或浓度。')


BREW_PLATES = {f'brew_{plot.__name__}': plot for plot in (
    liquid, lipids, particle, exchange, methods, denominators, recovery, chart, optics, dilute,
    area, burr, size, grinds, even, bypass, water, buffer, heat, time, fractions
)}
BREW_PLATES['brew_map'] = roadmap
