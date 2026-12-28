from functools import partial

from botanical import plate
from brewing import AMBER, BLUE, COFFEE, INK, WATER, arrow, circle, grit, shape
from pourover import GLASS, PAPER, SAND, move, oval
from roasting import PINE, RUST, bean, box, label, stroke


METAL = '#c4cbc0'
GOLD = '#e6af55'
ICE = '#e4f6fa'
PARTS = [
    ('一　速溶咖啡是怎样制成的', ['咖啡粉与速溶咖啡粉', '从厨房到咖啡工厂', '工厂如何萃取咖啡']),
    ('二　干燥、香气与浓缩咖啡液', ['喷雾干燥', '冷冻干燥', '两种干燥方法的取舍', '咖啡的香气去了哪里', '浓缩咖啡液']),
    ('三　胶囊咖啡的工程学', ['一颗咖啡胶囊的内部', '预先研磨的咖啡为什么能够保存', '胶囊咖啡机如何工作', '不同的胶囊系统']),
    ('四　认识与选择工业化咖啡', ['货架上的咖啡产品', '便利的代价', '速溶、胶囊与现磨咖啡的比较']),
]


def roadmap():
    art = ''
    count = 0
    top = 10
    for index, (heading, topics) in enumerate(PARTS):
        art += label(280, top+27, heading, 25)
        top += 40
        art += stroke(f'M40 {top+20}v{(len(topics)-1)*46}', INK)
        for topic in topics:
            count += 1
            art += circle(40, top+20, 6, RUST) + stroke(f'M46 {top+20}H65', INK)
            art += (f'<a href="#chapter13-{count}">' + box(65, top, 470, 41, [PAPER, GLASS, SAND, '#e7ebcf'][index])
                    + label(115, top+28, f'13.{count}', 22, RUST) + label(165, top+28, topic, 23, PINE, 'start') + '</a>')
            top += 46
        top += 6
    return (f'<figure id="instant-map"><svg role="group" aria-label="第十三章阅读导图" viewBox="0 0 560 {top}">'
            f'<rect width="560" height="{top}" fill="#f6efdd"/>{art}</svg>'
            '<figcaption>第十三章阅读导图　从工厂的萃取柱到家用胶囊机。</figcaption></figure>')


def jar(kind):
    art = shape('M-47 -45L-38 45Q0 55 38 45L47 -45Z', GLASS)
    if kind == 'powder':
        art += grit(-33, 9, 66, 33, 11)
    else:
        tint = {'water': WATER, 'milk': PAPER, 'weak': '#ba7842'}.get(kind, COFFEE)
        art += shape('M-43 -16L-37 44Q0 53 37 44L43 -16Z', tint)
        art += oval(0, -16, 43, 6, tint)
        if kind == 'sediment':
            art += grit(-33, 24, 66, 18, 6)
            art += grit(-35, -23, 70, 10, 7)
    return art + oval(0, -45, 47, 7, 'none') + stroke('M-37 -35L-30 31', PAPER, 3)


def bottle():
    return (shape('M-16 -55V-30Q-16 -24 -34 -14V48Q0 56 34 48V-14Q16 -24 16 -30V-55Z', COFFEE)
            + box(-20,-57,40,15,PINE) + box(-33,-4,66,39,PAPER) + bean(0,15,3,.29,25))


def pod(colour=RUST):
    return (shape('M-50 30L-33 -35Q0 -54 33 -35L50 30Z',colour)
            + shape('M-40 27L-27 -30L-16 -32L-23 29Z',GOLD,colour)
            + oval(0,-33,33,8,colour) + oval(0,32,55,8,METAL))


def strip(items, note, links=False, height=212):
    art = ''
    step = 548/len(items)
    for index, (name, icon) in enumerate(items):
        center = 6 + (index+.5)*step
        art += move(icon,center,87,min(1.23,step/146))
        art += label(center,height-26,name,21)
        if links and index:
            art += arrow(f'M{center-step/2-14} 90h28')
    return height, art, note


def route():
    art = bean(62,140,3,1,-28) + label(62,224,'熟豆')
    art += arrow('M110 140H144') + grit(148,108,66,66,11) + label(180,224,'研磨')
    art += arrow('M218 140H247V59H295') + move(pod(),352,55,.88) + label(477,63,'研磨粉胶囊')
    art += arrow('M247 140V241H295') + move(jar('coffee'),352,239,.92)
    art += label(351,168,'萃取、分渣') + label(354,316,'咖啡液')
    art += arrow('M406 241H452') + grit(462,212,65,65,13) + label(490,316,'速溶咖啡')
    art += label(433,207,'干燥',19,RUST)
    return 344, art, '研磨之后，只有下方这条路线在工厂里用水萃取。'


def column(level):
    art = shape('M-43 -50Q0 -88 43 -50V50Q0 88 -43 50Z',METAL)
    art += box(-34,-49,68,98,level) + grit(-30,-45,60,90,10)
    for offset in (-52,45):
        art += box(-50,offset,100,8,PAPER)
    return art


def factory(key):
    if key == 'glass':
        return strip([('研磨粉 · 留下湿渣',jar('sediment')),('纯速溶 · 重新溶开',jar('coffee'))],
                     '观察杯底和水面。两杯的颜色相近，残留物却不同。')
    if key == 'return':
        return strip([('提取液',jar('coffee')),('干燥颗粒',jar('powder')),('加水复溶',jar('coffee'))],
                     '第一次加水为了萃取，第二次加水为了复溶。',True)
    if key == 'history':
        tin = box(-42,-50,84,100,RUST) + box(-45,-53,90,15,METAL) + label(0,10,'1938',26,PAPER)
        return strip([('罐装速溶',tin),('1952 · 纯咖啡',jar('powder')),('冻干颗粒',grit(-45,-36,90,72,18))],
                     '雀巢的早期配方演变与后来的冻干工艺。')
    if key == 'columns':
        art = label(52,45,'清水',21,BLUE) + label(490,45,'提取液',21,RUST)
        for index,name in enumerate(['旧粉','中间柱','新粉']):
            center = 124+index*155
            art += move(column([WATER,SAND,AMBER][index]),center,140)
            art += label(center,256,name)
            if index < 2:
                art += arrow(f'M{center} 69V40h77V225h78V212')
        art += arrow('M52 60V226H124V212') + arrow('M434 69V38H451')
        art += arrow('M437 278H124') + label(280,310,'换柱时，粉的使用阶段向左递进',20)
        return 332,art,'三柱示意。液体向右逐级变浓，粉留在各自的柱内。'
    if key == 'heat':
        rings = ''.join(stroke(f'M{offset} -42q-14 -13 0 -30',BLUE) for offset in [-26,0,26])
        return strip([('敞口 · 常压',jar('water')+rings),('密闭萃取柱 · 加压',move(column(WATER),0,0,.87))],
                     '压力升高，液态水可以达到更高的温度。')
    if key == 'clarify':
        mesh = shape('M-55 -46H55L10 20V49H-10V20Z',METAL) + grit(-31,-39,62,24,8)
        mesh += stroke('M-35 -14H35',COFFEE,4)
        return strip([('悬浮细粉',jar('sediment')),('截留固体',mesh),('澄清液',jar('coffee'))],
                     '图中只画过滤这一步。滤网拦住悬浮颗粒，滤液仍有颜色。',True)
    if key == 'tower':
        art = shape('M150 57H350V198L263 286H237L150 198Z',GLASS)
        art += box(213,27,74,31,METAL)+shape('M234 57H266L258 77H242Z',INK)
        art += label(115,30,'浓缩液') + arrow('M157 24H202V38H211')
        art += label(418,38,'热风') + arrow('M391 31H315V96')
        for row in range(1,10):
            for offset in range(-row,row+1):
                spread = min(83,row*12,207-row*18)
                art += circle(250+offset*spread/row,76+row*18+(offset%2)*6,5-row*.31,AMBER if row<5 else COFFEE)
        art += arrow('M250 286v34') + label(309,316,'粗粉')
        art += arrow('M350 166H432V193') + label(436,143,'含尘排风')
        art += shape('M412 197H478V231L451 271H439L412 231Z',METAL)
        art += arrow('M467 196H522V171') + arrow('M445 271V305') + label(445,330,'回收细粉')
        art += label(72,98,'雾化喷嘴')+stroke('M85 108L243 72',INK)+label(74,212,'干燥区')+stroke('M116 204H167',INK)
        return 340,art,'并流喷雾干燥塔与细粉分离器。图中省去风机和回粉管路。'
    if key == 'drop':
        stages = []
        for index,name in enumerate(['湿液滴','表面结壳','干燥颗粒']):
            radius = 49-8*index
            icon = circle(0,0,radius,AMBER,INK)
            icon += circle(0,0,radius-[2,10,25][index],[WATER,WATER,PAPER][index])
            for offset in range(4-index*2):
                icon += f'<g transform="rotate({offset*90})">' + arrow('M0 -41V-61') + '</g>'
            stages.append((name,icon))
        return strip(stages,'蒸发逐渐减慢。浅蓝表示含水较多的区域。末图以空心颗粒为例。')
    if key == 'cluster':
        art = ''.join(circle(17*index,18*row,9,AMBER,INK) for row in range(-2,3)
                      for index in range(-2,3) if abs(index)+abs(row)!=1 and (index,row)!=(0,0))
        return strip([('细粉',grit(-44,-36,88,72,8)),('团聚造粒',art),('水进入空隙',art+arrow('M0 -61V-9'))],
                     '许多细粒黏在一起，也能形成一颗粗粒。',True)
    raise KeyError(key)


def slab(stage):
    art = box(-64,-51,128,102,COFFEE)
    for row in range(3):
        for col in range(4):
            tint = ICE if row>=stage else PAPER
            art += move(shape('M-13 -9L-3 -14L12 -8L11 10L-8 13Z',tint,BLUE if row>=stage else INK),
                        -45+col*30,-32+row*32)
    if stage==1:
        for offset in [-42,17]:
            art += arrow(f'M{offset} -12V-68')
    return art


def freeze(key):
    if key == 'belt':
        belt = box(-64,-4,128,35,METAL) + circle(-46,13,12,PAPER,INK) + circle(46,13,12,PAPER,INK)
        belt += shape('M-56 -6V-24H56V-6Z',COFFEE) + arrow('M-36 45H42')
        return strip([('预冻稠浆',jar('coffee')),('带上冻结',belt),('破碎筛分',grit(-44,-36,88,72,18))],
                     '冻块在低温下破碎，按粒径筛分后再装盘。',True)
    if key == 'phase':
        art = shape('M65 24H248L276 160Q163 242 65 252Z',WATER,'none')
        art += shape('M248 24H481Q391 122 276 160Z',PAPER,'none')
        art += stroke('M65 23V280H522',PINE,3)+stroke('M65 252Q163 242 276 160Q391 122 481 24M276 160L248 24',BLUE,3)
        art += label(156,105,'冰',27)+label(341,74,'液态水',23)+label(424,226,'水蒸气',24)
        art += circle(276,160,6,RUST)+label(343,172,'三相点',21,RUST)
        art += arrow('M108 214H310')+label(240,250,'等压供热',19,RUST)
        art += label(34,48,'压')+label(34,76,'力')+label(470,310,'温度 →')
        return 330,art,'纯水相图局部，坐标不按比例。三相点约为 0.01 ℃、611.7 帕。'
    if key == 'dryer':
        art = box(22,65,270,207,GLASS)+box(345,65,138,207,WATER)
        art += label(150,39,'低压干燥室')+label(412,39,'冷凝器')
        for top in (127,227):
            art += box(47,top,210,10,METAL)+grit(57,top-30,190,28,14)
            art += stroke(f'M60 {top+12}H244',RUST,6)
            for left in (88,148,208):
                art += arrow(f'M{left} {top-29}v-22')
        art += stroke('M292 159H345',GLASS,31)+arrow('M271 159H366')
        art += label(318,132,'水蒸气',18)
        for top in (88,130,172,214):
            art += box(379,top,78,29,ICE)+stroke(f'M385 {top+14}h66',BLUE,6)
        art += arrow('M483 157H522V234')+circle(522,254,19,PAPER,INK)
        art += label(481,304,'真空泵')+label(150,304,'红线 · 加热板',21,RUST)+label(384,304,'凝华',21,BLUE)
        return 330,art,'托盘式冻干机。热量送到物料处，水蒸气在更冷的盘管上凝华。'
    if key == 'front':
        return strip([('冻结',slab(0)),('干层向内推进',slab(1)),('冰已除去',slab(3))],
                     '浅蓝为冰，米白为孔。二次干燥除去的是褐色骨架中残余的水。')
    if key == 'pores':
        left = slab(0)
        right = slab(3)
        for offset in (-30,30):
            left += circle(offset,0,16,GOLD,INK)
            right += circle(offset,0,16,GOLD,INK)
        right += stroke('M-46 30L-30 0L-14 -32V-56',PAPER,10)
        right += arrow('M-46 30L-30 0L-14 -32V-68')
        return strip([('冰晶与预留气孔',left),('升华后的孔道',right)],'金色圆孔在冻结时引入，浅蓝的冰升华后留下米白色的孔。箭头表示一条连通的路径。')
    if key == 'parallel':
        art = ''
        for index,row in enumerate([['雾化','热风蒸发','收粉'],['冻结','低压升华','解吸']]):
            for col,name in enumerate(row):
                left,top = 23+185*col,26+95*index
                art += box(left,top,142,66,[SAND,WATER][index])+label(left+71,top+41,name,24)
                if col:
                    art += arrow(f'M{left-41} {top+33}h38')
        return 214,art,'上排是喷雾干燥，下排是冷冻干燥。两排不共用时间刻度。'
    if key in ('bars','loss'):
        rows = [('浓缩液',100),('冻干',73.39),('喷雾干燥',45.13)] if key=='bars' else [('提取液',100),('浓缩液',43.94)]
        art = ''
        for index,(name,value) in enumerate(rows):
            top = 26+index*62
            art += label(114,top+25,name,21,PINE,'end')+box(132,top,312,35,PAPER)
            art += box(132,top,3.12*value,35,[INK,BLUE,AMBER][index])+label(495,top+26,f'{value:.0f}%',22)
        caption = ('工业干燥前后，以浓缩液为 100%。' if key=='bars' else
                   '浓缩前后，以原提取液为 100%。这里的约 44% 是图 13·17 的比较基准。')
        return len(rows)*62+30,art,'顶空分析测得的目标挥发物总量：'+caption
    if key == 'recovery':
        art = box(24,108,108,94,SAND)+label(78,161,'闪蒸罐')
        art += label(78,38,'提取液')+arrow('M78 49V104')
        for left,name in [(172,'蒸馏塔'),(302,'两级冷凝'),(432,'冷藏')]:
            art += box(left,36,103,62,WATER)+label(left+51,75,name)
        art += arrow('M132 126H148V67H169')+arrow('M275 67H300')+arrow('M405 67H430')
        art += label(248,132,'含香气的蒸气',20,BLUE)+stroke('M148 125H178',INK)+circle(148,125,4,INK)
        art += arrow('M483 99V228')+arrow('M78 204V259H180')
        art += box(183,229,149,62,SAND)+label(258,267,'蒸发浓缩')+arrow('M333 259H422')
        art += box(425,230,110,62,PAPER)+label(480,268,'合流')
        art += label(400,170,'芳香馏出液',20,BLUE)+stroke('M456 163H483',INK)+circle(483,163,4,INK)
        art += label(214,209,'闪蒸后的咖啡液',19,INK)+stroke('M135 202L135 218H110V259',INK)+circle(110,259,4,INK)
        art += arrow('M480 293V320H336')+label(272,327,'去干燥')
        return 351,art,'闪蒸后的两条路线。回收液绕过主蒸发器，干燥前再与浓缩液混合。'
    if key == 'molecule':
        art = stroke('M84 54L42 85L57 135H111L126 85ZM51 89L63 126M105 126L117 89',PINE,3)
        art += circle(84,54,15,'#f6efdd')+label(84,63,'O',26,RUST)+stroke('M126 85L147 80M206 80L222 80',PINE,3)
        art += label(176,88,'CH₂',24)+label(244,88,'SH',24,RUST)
        art += label(148,193,'2-呋喃甲硫醇',22)
        art += label(337,104,'H₃C',23)+label(507,104,'CH₃',23)
        art += stroke('M364 96H380M407 96H437M463 96H480M390 81V56M398 81V56M446 111V136M454 111V136',PINE,3) + label(394,104,'C',23) + label(450,104,'C',23)
        art += label(394,50,'O',25,RUST)+label(450,160,'O',25,RUST)+label(424,193,'2,3-丁二酮',22)
        return 220,art,'左侧五元环含一个氧，侧链末端是巯基。右侧有两个相邻的羰基。'
    if key == 'bottle':
        return strip([('冷萃 · 萃取条件',jar('weak')),('浓缩液 · 浓度',bottle()),('意式 · 冲煮方式',move(jar('coffee'),0,12,.72))],
                     '三个名称各说了一件事，冷萃咖啡也能做成浓缩液。')
    if key == 'dilute':
        art = move(bottle(),72,84)+label(72,186,'一份原液')
        for index in range(3):
            art += move(jar('water'),188+index*62,84,.6)
        art += label(250,186,'三份水')+label(132,93,'＋',29)+arrow('M353 84H404')
        art += move(jar('weak'),477,82,1.3)+label(477,186,'共四份')
        return 215,art,'按体积量取的冲调示例。不同产品的建议稀释比例不同。'
    raise KeyError(key)


def shell():
    return shape('M-87 42H-72L-52 -50Q0 -66 52 -50L72 42H87V49H65L45 -44Q0 -55 -45 -44L-65 49H-87Z',METAL)


def foil():
    return box(-87,49,174,6,METAL)


def studs():
    art = shape('M-94 96V52H-65V96Z M65 96V52H94V96Z',METAL)
    art += '<g transform="scale(.7 1)">'
    for offset in range(-72,73,36):
        art += move(shape('M-16 96V79L-6 60H6L16 79V96Z',METAL),offset,0)
    return art + '</g>'


def opened(stage):
    art = studs()
    art += shape('M-87 42H-72L-52 -50L-16 -55V-47L-45 -44L-65 49H-87Z',METAL)
    art += shape('M87 42H72L52 -50L16 -55V-47L45 -44L65 49H87Z',METAL)
    art += shape('M-12 -92H12V-40L-12 -25Z',WATER)
    art += grit(-43,-18,86,62,12)
    if stage == 0:
        return art + stroke('M-87 50H87',RUST,4)
    art += arrow('M0 -78V12')
    art += stroke('M-87 50H-65L-54.6 60M54.6 60L65 50H87',RUST,4)
    art += '<g transform="scale(.7 1)">'
    for left in range(-72,73,36):
        art += stroke(f'M{left-6} 60h12',RUST,4)
        if left < 72:
            if stage == 1:
                art += move(stroke('M6 60L18 74L30 60',RUST,4),left,0)
            else:
                art += move(stroke('M11 66L18 74L30 60',RUST,4),left,0)
                art += move(stroke('M9 61L18 78V117',COFFEE,3),left,0)
    return art + '</g>'


def capsule(key):
    if key=='explode':
        art = move(shell(),247,82,1.22)+move(grit(-63,-21,126,42,14),247,192)
        art += oval(247,275,106,14,METAL)
        for top,left,name in [(53,315,'杯身'),(135,350,'凸缘'),(190,302,'研磨粉'),(275,353,'封口膜')]:
            art += stroke(f'M{left} {top}H414',INK)+label(474,top+7,name)
        art += label(69,42,'进水端',20,BLUE)+arrow('M69 56V260')+label(69,292,'出液端',20)
        return 316,art,'压力式研磨咖啡胶囊的分解图。按水流方向摆放，宽口朝下。'
    if key=='bed':
        art = move(shell()+grit(-41,-31,82,78,10)+foil(),155,104,1.28)
        art += move(studs(),155,118,1.28)
        art += label(392,87,'用后随胶囊取出')+stroke('M258 162L330 99H475',INK)
        art += label(399,248,'留在机器里')+stroke('M254 227H459',INK)
        return 280,art,'封口膜下的凸台属于承托板。为看清两者，图中把间距拉开。'
    if key=='seal':
        art = ''
        for index,name in enumerate(['封装前','氮气置换后']):
            center = 136+index*284
            art += move(shell()+grit(-40,-7,80,55,11)+(foil() if index else ''),center,109,1.32)
            for count in range(10):
                art += circle(center-45+count%5*22,64+count//5*24,6,
                              RUST if count in ([1,4,7] if not index else [7]) else BLUE)
            art += label(center,227,name)
        return 255,art,'红点代表氧，蓝点代表氮。置换只能降低残氧，点数不表示比例。'
    if key=='film':
        art = ''
        for index,(name,tint) in enumerate([('外层 · 支撑',SAND),('中间层 · 阻隔',BLUE),('内层 · 热封',METAL)]):
            top = 45+index*53
            art += shape(f'M42 {top}l86 -24h186l-86 24Z',tint)
            art += stroke(f'M253 {top-10}H358',INK)+label(447,top-3,name)
        art += label(150,204,'包装内部',20,COFFEE)
        return 230,art,'一种多层膜的功能分工。实际包装还可能有黏合层和涂层。'
    if key=='machine':
        art = shape('M28 48H116V185H28Z',GLASS)+box(33,81,78,99,WATER)
        art += arrow('M116 156H159')+circle(186,156,26,METAL,INK)+shape('M174 142L204 156L174 170Z',BLUE)
        art += arrow('M212 156H238')+box(240,71,119,114,SAND)
        art += stroke('M241 156H337V137H260V115H337V94H301V71',BLUE,6)
        art += arrow('M301 71V35H460V61')+move(shell()+foil()+grit(-42,-28,84,74,11),460,102,.72)
        art += arrow('M460 145V188')+move(jar('coffee'),460,216,.57)
        for left,name in [(72,'水箱'),(186,'泵'),(300,'加热块'),(460,'冲煮腔')]:
            art += label(left,278,name)
        return 300,art,'一种压力式机器的主水路。机器实际安装时，胶囊也可横放。'
    if key=='pierce':
        stages = [(title,move(opened(stage),0,0,.72)) for stage,title in
                  enumerate(['刺穿杯底','膜紧贴凸台','膜破开出液'])]
        return strip(stages,'红线为封口膜，两端压在凸缘下。咖啡液穿过膜上的裂口，经凸台间的孔流出。',False,250)
    if key=='resistance':
        art = ''
        for index,name in enumerate(['粗颗粒之间','细粉填入孔隙']):
            center = 138+index*282
            for row in range(3):
                for col in range(4):
                    left,top = center-84+56*col,48+54*row
                    art += circle(left,top,25,AMBER,INK)
                    if index and row<2 and col<3:
                        art += circle(left+28,top+27,12,COFFEE)
            art += label(center,222,name)
        return 249,art,'相同的大颗粒排列下，细粉会改变水能通过的空隙。'
    if key=='lungo':
        art = ''
        for index in range(2):
            left = 120+index*268
            art += move(pod(),left,60,.77)+arrow(f'M{left} 97V137')
            art += move(jar('weak'),left,165,.64)
        art += move(jar('water'),486,67,.64)+arrow('M486 105V148H425')
        art += label(120,240,'长杯 · 流过粉层')+label(399,240,'小杯 · 另加热水')
        return 267,art,'两颗同款胶囊，两条水路。右图加到相同杯量。'
    if key=='spin':
        art = move(shell()+foil()+grit(-43,-27,86,72,9),127,127,1.05)
        art += arrow('M127 29V214')+label(127,258,'穿流式 · 侧视')
        art += circle(402,127,94,METAL,INK)+circle(402,127,81,AMBER,INK)+circle(402,127,30,WATER,INK)
        for index in range(12):
            art += f'<g transform="translate(402 127) rotate({30*index})">'+circle(0,-86,4,COFFEE)
            if index%3==0:
                art += arrow('M0 -21V-80')
            art += '</g>'
        art += arrow('M325 49A108 108 0 0 1 500 82')+label(402,135,'水')+label(402,258,'旋转式 · 俯视')
        return 286,art,'右图以圆点表示周边出口，不对应特定型号的孔数。'
    if key=='duo':
        art = shape('M47 57H214L197 210H64Z',GLASS)+shape('M58 58L83 158H178L203 58Z',PAPER)
        art += grit(84,89,92,61,9)+stroke('M59 58L83 158H178L203 58',INK,4)
        art += shape('M121 12H139V68L121 78Z',WATER)
        art += shape('M121 237V181L139 171V237Z',METAL)
        art += arrow('M130 16V85')+arrow('M130 179V236')
        art += label(132,263,'滤纸与集液腔')+move(pod(PINE),350,81,.87)+move(pod(GOLD),476,81,.87)
        art += label(350,154,'咖啡')+label(476,154,'乳粉')+arrow('M350 165L392 194')+arrow('M476 165L434 194')
        art += move(jar('weak'),413,222,.51)
        return 286,art,'左：出液针穿过外杯，针尖停在滤纸下方。右：两颗胶囊合做一杯奶咖。'
    raise KeyError(key)


def guide(key):
    if key=='packages':
        pack = shape('M-35 -57H35V57H-35Z',PINE)+label(0,8,'VIA',24,PAPER)
        for top in (-49,49):
            pack += stroke(f'M-31 {top}h62',SAND,3)
        return strip([('可溶颗粒',grit(-40,-40,80,80,16)),('混合装',pack),('微研磨粉',grit(-40,-40,80,80,6))],
                     '一条混合型咖啡粉可以同时含有两类颗粒。图中未按比例放大。')
    if key=='mix':
        art = label(135,46,'三合一 · 质量占比')
        for index in range(100):
            art += circle(59+17*(index%10),76+17*(index//10),7,COFFEE if index<9 else SAND)
        art += label(137,278,'咖啡占 9%',23,COFFEE)
        art += label(407,46,'浓缩液 · 体积配比')+move(bottle(),345,155)+move(jar('water'),481,155)
        art += label(412,167,'＋',30)+label(413,278,'原液与水 1∶1',23,BLUE)
        return 306,art,'左图每点代表总质量的 1%。右图按相同体积量取，不比较容器大小。'
    if key=='number':
        art = ''
        for index,tint in enumerate(['#e2b149','#dd8c44','#bb6642','#a64b31','#6f4539','#323938']):
            center = 60+index*88
            art += move(shape('M-37 -36H37L29 42H-29Z',tint)+box(-40,-45,80,14,PAPER)
                        +label(0,23,str(index+1),34,PAPER),center,92)
        return 184,art,'三顿半数字系列。图中配色仅供辨认编号，不能用来比对咖啡豆的烘焙度。'
    if key=='cost':
        art = ''
        for index in range(5):
            left = 68+106*index
            art += move(pod(),left-23,47,.38)+move(pod(),left+23,47,.38)
            art += arrow(f'M{left} 79V107')+move(jar('coffee'),left,149,.7)
        return 213,art,'如果每杯用两颗，十颗便是五杯。'
    if key=='cycle':
        art = move(bean(0,0,4,1),75,95) + label(75,193,'种植加工')
        art += box(158,18,381,206,GLASS)+move(pod(),226,93,.82)+move(jar('coffee'),349,93,.8)
        art += move(pod(METAL),473,80,.7)+grit(440,115,66,22,11)
        for left,name in [(226,'包装运输'),(349,'冲煮用电'),(473,'废物处置')]:
            art += label(left,191,name)
        return 246,art,'浅绿框标出这项简化研究的主要范围。换一个边界，账目也会变。'
    if key=='cups':
        return strip([(code,jar('coffee')) for code in ('628','315','842','591')],
                     '由同伴保管杯码与样品的对应表。')
    raise KeyError(key)


def render(number, draw):
    height, art, note = draw()
    name = f'instant{number}'
    marker = (f'<defs><marker id="{name}-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
              f'<path d="M0 0L6 3L0 6Z" fill="{RUST}"/></marker></defs>')
    return plate(name,number,height,marker+art,note,chapter=13)


INSTANT_PLATES = {'instant_map': roadmap, 'instant_route': partial(render,1,route)}
for group, names in [
    (factory, 'glass return history columns heat clarify tower drop cluster'),
    (freeze, 'belt phase dryer front pores parallel bars loss recovery molecule bottle dilute'),
    (capsule, 'explode bed seal film machine pierce resistance lungo spin duo'),
    (guide, 'packages mix number cost cycle cups'),
]:
    for topic in names.split():
        INSTANT_PLATES['instant_'+topic] = partial(render,len(INSTANT_PLATES),partial(group,topic))
