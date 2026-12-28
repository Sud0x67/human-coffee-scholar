from functools import partial

from botanical import plate
from brewing import AMBER, BLUE, COFFEE, INK, WATER, arrow, circle, grit, shape, vessel
from pourover import GLASS, PAPER, SAND, move, oval
from roasting import PINE, RUST, box, label, stroke


TEA = '#cf935a'
STEEL = '#8eaba4'
PARTS = [
    ('一　浸泡与过滤', ['水与咖啡粉如何分离', '滤纸、金属网与滤布']),
    ('二　法压壶与爱乐压', ['法压壶的结构与原理', '两种法压冲煮方法', '爱乐压的结构与压力', '爱乐压的经典配方']),
    ('三　低温萃取', ['冷萃、冰滴与冰咖啡', '低温萃取的科学', '冷萃真的更甜吗', '在家制作冷萃咖啡']),
    ('四　虹吸壶与冲煮选择', ['虹吸壶的结构', '水为什么会上升和回落', '制作一壶虹吸咖啡', '四种冲煮方式的选择']),
]


def roadmap():
    art = ''
    count = 0
    top = 8
    for index, (heading, topics) in enumerate(PARTS):
        art += label(280,top+28,heading,24)
        top += 40
        art += stroke(f'M45 {top+20}v{(len(topics)-1)*46}',INK)
        for topic in topics:
            count += 1
            art += circle(45,top+20,6,RUST) + stroke(f'M51 {top+20}H73',INK)
            art += (f'<a href="#chapter11-{count}" aria-label="11.{count} {topic}">'
                    + box(73,top,455,41,[PAPER,GLASS,'#f4dfc1','#e7ebcf'][index])
                    + label(124,top+28,f'11.{count}',21,RUST)
                    + label(177,top+28,topic,22,PINE,'start') + '</a>')
            top += 46
        top += 5
    return ('<figure id="immersion-map"><svg role="group" aria-label="第十一章阅读导图" viewBox="0 0 560 838">'
            '<rect width="560" height="838" fill="#f6efdd"/>' + art +
            '</svg><figcaption>第十一章阅读导图　浸泡、过滤与水的去向。</figcaption></figure>')



def strip(items, note, height=240):
    art = ''
    width = 560 / len(items)
    for index, (drawing, title) in enumerate(items):
        center = (index+.5)*width
        art += move(drawing,center,0) + label(center,height-19,title,21)
    return height, art, note


def french(level, floating=False):
    art = stroke('M48 97Q107 84 68 162L48 170',PINE,8)
    art += shape('M-49 72L-61 59H49V187H-49Z',GLASS,PINE)
    art += shape('M-47 96H47V184H-47Z',TEA,'none')
    art += grit(-45,95 if floating else 165,90,20,10)
    art += stroke('M-50 63H50M-52 188H52',PINE,7)
    art += stroke(f'M0 {level-107}V{level}',INK,5)+oval(0,level-107,13,8,PINE)
    art += stroke(f'M-47 {level}h94',PINE,6)
    if level>120:
        art += arrow(f'M-24 {level+14}v-54')+arrow(f'M24 {level+14}v-54')
    return move(art,0,39,.82)


def aero(stage):
    level = [30,52,93][stage]
    art = move(vessel(0,197,COFFEE,[10,22,68][stage]),0,70,.65)
    art += shape('M-34 47V127H34V47',GLASS,PINE)
    art += shape(f'M-32 {108 if stage==2 else 74}H32V125H-32Z',TEA,'none')
    art += grit(-30,116,60,10,9)+stroke('M-44 130H44',PINE,7)+stroke('M-32 126H32',PAPER,3)
    for hole in range(-24,25,8):
        art += stroke(f'M{hole} 128v5',GLASS,2)
    if stage:
        art += shape(f'M-30 {level}v-42h60v42Z',STEEL,PINE)
        art += stroke(f'M-36 {level-42}h72M-33 {level}h66',PINE,7)
    for position in range(4):
        art += stroke(f'M22 {60+position*16}h9',PINE)
    if stage!=1:
        art += circle(0,145,4,COFFEE)
    if stage==2:
        art += arrow('M0 12V45') + arrow('M-13 133V158')
    return art


def jar():
    return (shape('M-43 53H43V67L55 80V188H-55V80L-43 67Z',GLASS,PINE)
            + stroke('M-48 51H48',PINE,12)+shape('M-53 91H53V186H-53Z',TEA,'none')
            + grit(-51,156,102,30,10)+stroke('M-42 76V145',PAPER,4))


def paths():
    return strip([(move(french(148),-7,5,.9),'网向下移'),(move(aero(2),0,3,.88),'压入杯中'),
                  (move(jar(),0,6,.9),'浸泡后倒滤'),(move(syphon('overview'),0,7,.54),'沿管回流')],
                 '法压、爱乐压、浸泡式冷萃和虹吸。法压壶里，滤网向下，咖啡相对滤网向上流。',218)


def mesh():
    items = []
    for index, title in enumerate(['金属网','滤纸','滤布']):
        art = box(-81,14,162,171,GLASS)+grit(-67,25,134,34,16)
        for row in range(4):
            if index==0:
                art += stroke(f'M-66 {66+row*28}h132',BLUE,3)
            elif index==1:
                for offset in [0,8,14]:
                    art += stroke(f'M-66 {72+row*24+offset}q38 -31 72 0t60 -5',INK,3)
            else:
                art += stroke(f'M-66 {72+row*26}q19 -9 38 0t38 0t38 0t18 0',INK,12)
        if index!=1:
            for column in range(6):
                art += stroke(f'M{-60+column*24} 61v96',STEEL,3 if not index else 11)
        items.append((art,title))
    return strip(items,'三种滤材的纹理示意。放大倍数不同，不能按图中的孔隙大小判断哪种滤得更细。',232)


def sediment():
    items = []
    for count, title in [(28,'金属网'),(4,'再过一次滤纸')]:
        art = oval(0,105,88,84,PAPER)+oval(0,105,70,65,SAND)
        for index in range(count):
            left = (index*29)%99-50
            art += circle(left,160-left**2/110-index%5*3,2.6,COFFEE)
        items.append((art,title))
    return strip(items,'喝完后俯看杯底。深色小点代表留下的细粉，数量仅作示意。')


def disc(kind):
    art = oval(0,0,77,22,STEEL)
    if kind==0:
        art += oval(0,0,62,16,PAPER)
        for side in (-1,1):
            for left in range(-70,71,7):
                art += circle(left,side*19*(1-(left/72)**2)**.5,4,STEEL,PINE)
    if kind==1:
        for left in range(-70,71,7):
            depth = 21*(1-(left/77)**2)**.5
            art += stroke(f'M{left} {-depth}V{depth}',PINE,1)
        for top in range(-18,19,6):
            width = 76*(1-(top/22)**2)**.5
            art += stroke(f'M{-width} {top}H{width}',PINE,1)
    if kind==2:
        for left in range(-55,56,22):
            for top in [-8,6]:
                art += oval(left,top,7,3,PAPER)
    return art+oval(0,0,9,4,PINE)


def parts():
    art = move(french(141),108,31)+stroke('M333 16V62',INK,6)
    for index, title in enumerate(['弹簧圈','细网','托板']):
        top = 62+index*63
        art += move(disc(index),333,top)+stroke(f'M411 {top}h27',INK)+label(488,top+7,title)
    return 245,art,'一款三片式法压滤盘，右侧按安装顺序拆开。'


def wash():
    items = []
    for index,title in enumerate(['刷净弹簧缝','冲洗网边','清掉夹层积粉']):
        art = move(disc(index),0,116)+circle(48,127,21,'none',RUST)+arrow('M23 41L43 101')
        items.append((art,title))
    return strip(items,'拆开后容易漏洗的三个位置。',206)


def apparatus():
    art = move(aero(1),258,5,1.42)
    for top,width,title in [(34,215,'推杆'),(78,215,'密封头'),(95,277,'空气'),(137,297,'咖啡液'),(184,225,'滤纸'),(191,310,'滤盖'),(248,308,'耐热杯')]:
        left = width<230
        art += stroke(f'M{width} {top}H{150 if left else 396}',INK)
        art += label(94 if left else 455,top+6,title)
    return 312,art,'正放的爱乐压。滤盖托住圆滤纸，密封头与液面之间留有空气。'


def resistance():
    items=[]
    for size,title in [(16,'颗粒之间有空隙'),(7,'细粉挤在一起')]:
        art = box(-94,32,188,137,GLASS)+grit(-88,93,176,64,size)
        art += stroke('M-91 159H91',PAPER,7)+stroke('M-93 166H93',PINE,5)
        for left in [-55,0,55] if size==16 else [0]:
            art += arrow(f'M{left} 47v38')
            art += circle(left,188,5,COFFEE)
        items.append((art,title))
    return strip(items,'下压时滤纸上方的粉层。细粉多、粉层紧，水更难通过。')


def sequence(title, rows, note):
    art = label(280,37,title,24)
    for index,(key,value) in enumerate(rows):
        top = 57+index*55
        art += box(24,top,512,49,[GLASS,PAPER][index%2])
        art += label(112,top+32,key,21,RUST)+label(209,top+32,value,21,PINE,'start')
    return top+68,art,note


def bypass():
    art = move(aero(2),278,30)+vessel(468,226,TEA,85)
    art += vessel(89,219,WATER,77)+arrow('M153 143L231 91')+arrow('M324 190H396')
    art += arrow('M85 99Q258 -26 465 95')+label(280,23,'60 克旁路水',20)
    art += label(152,93,'150 克',20)+label(91,253,'210 克水')+label(469,260,'兑水后')
    return 283,art,'上方的水绕过咖啡粉，直接加入滤好的咖啡。'


def drinks(kind):
    if kind=='cold':
        tower = vessel(0,205,COFFEE,39,.72)+shape('M-39 22V75H39V22',WATER,PINE)
        tower += stroke('M0 75V85M-9 80H9',INK,4)+circle(0,96,4,BLUE)
        tower += shape('M-37 106L-30 126H30L37 106',SAND,PINE)+grit(-30,108,60,16,8)+circle(0,146,3,COFFEE)
        return strip([(jar(),'浸泡式冷萃'),(tower,'冰滴咖啡')],'左边的水和粉一起静置，右边的水逐滴穿过粉床。',260)
    if kind=='iced':
        glass = vessel(0,205,TEA,73,.83)
        for left,top in [(-22,149),(15,146),(3,173)]:
            glass += move(box(-13,-13,26,26,GLASS),left,top)
        cone = shape('M-60 31L-8 98H8L60 31',PAPER,PINE)+shape('M-37 61L-9 95H9L37 61',COFFEE)
        shot = shape('M-53 24L-38 81H38L53 24',PAPER,PINE)+oval(0,24,53,11,COFFEE)
        shot += stroke('M42 66Q85 25 51 36',INK,5)
        return strip([(glass+cone+circle(0,110,4,COFFEE),'日式冰手冲'),(glass+shot+arrow('M0 88V112'),'冰美式')],
                     '热咖啡遇上冰块。左边用滤杯冲，右边另做一份意式浓缩。',252)
    foam = vessel(0,194,COFFEE,90,1.2)+oval(0,87,67,12,SAND)
    for index in range(38):
        foam += circle(-57+(index*23)%114,86+index%10,3,PAPER)
    bottle = shape('M-21 33V69L-48 89V193H48V89L21 69V33Z',COFFEE,PINE)
    bottle += stroke('M-25 33H25',PINE,12)+box(-43,106,86,54,PAPER)+label(0,140,'浓缩液',20)
    return strip([(foam,'氮气冷萃'),(bottle,'冷萃浓缩液')],'一杯看泡沫，一瓶看标签上的稀释建议。',244)


def grain():
    art = box(14,14,532,238,WATER)+shape('M46 99L94 45L245 56L290 158L216 231L76 206Z',TEA)
    for top in [89,131,173]:
        for left in [104,151,198]:
            art += oval(left,top,19,17,COFFEE)
    art += stroke('M151 133V110H222V150H260L309 113',PAPER,6)
    art += arrow('M151 133V110H222V150H260L330 94')+arrow('M266 171L316 192')
    art += label(420,82,'从内部扩散')+label(418,200,'从表面溶出')
    return 267,art,'咖啡颗粒剖面示意。深色为细胞内部，折线表示穿过孔隙的一条路径。'


def study():
    art=''
    for index,title in enumerate(['咖啡样品','烘焙程度','起始水温']):
        center = 97+183*index
        art += label(center,38,title)
        for row,item in enumerate([['甲','乙','丙'],['浅','中','深'],['4 ℃','22 ℃','92 ℃']][index]):
            art += box(center-67,55+row*45,134,39,[GLASS,SAND,PAPER][index])+label(center,82+row*45,item)
        if index<2:
            art += label(center+92,131,'×',28,RUST)
    return 251,art+label(280,229,'27 种组合　同为 2% TDS，4 ℃ 品尝',22),'每一款咖啡都经历三种烘焙程度和三种浸泡温度。'


def dilute():
    items=[]
    for index,title in enumerate(['原液','加半份水','加等量水']):
        art = vessel(0,170,[COFFEE,AMBER,TEA][index],47+23*index,1.16)
        art += label(0,38,f'{100+50*index} 克',21,RUST)
        items.append((art,title))
    return strip(items,'左杯是原液。中杯的浓度约为原液的三分之二，右杯约为一半。',222)


def syphon(stage):
    clip = 'bowl-'+stage
    if stage=='overview':
        stage = 'return'
    base = 'M-28 143V186C-120 225 -78 310 0 310S120 225 28 186V143Z'
    high = stage in ('hold','return')
    upper = {'rise':111,'hold':51,'return':83}.get(stage,133)
    lower = {'rise':238,'hold':291,'return':259}.get(stage,214)
    colour = TEA if stage=='return' else WATER
    art = stroke('M-104 319H104M-91 318V174H-31M-41 173H41',PINE,7)
    art += shape(base,GLASS,PINE)
    art += f'<clipPath id="{clip}"><path d="{base}"/></clipPath>'
    art += f'<rect x="-84" y="{lower}" width="168" height="108" fill="{colour}" clip-path="url(#{clip})"/>'
    art += stroke(base,PINE,2)+shape('M-28 142H-13V160H-28ZM13 142H28V160H13Z',INK)
    initial = stage in ('anatomy','setup')
    if initial:
        art += shape(f'M-12 125V{lower}H12V125',GLASS,'none')
    else:
        art += shape('M-12 125V291H12V125',colour,'none')
    art += stroke('M-12 125V291M12 125V291',PINE,2)
    art += shape('M-70 13V116Q-70 134 -45 134H45Q70 134 70 116V13',GLASS,'none')
    if stage not in ('anatomy','setup'):
        art += shape(f'M-68 {upper}V118Q-68 132 -45 132H45Q68 132 68 118V{upper}',TEA,'none')
    art += stroke('M-78 13H-70V116Q-70 134 -45 134H-12M78 13H70V116Q70 134 45 134H12',PINE,3)
    art += stroke('M-48 127H48',INK,8)+stroke('M-48 123H48',PAPER,4)
    art += stroke('M-6 130v127q0 10 -2 20v16h24v-9',INK,1.7)
    for top in range(145,250,7):
        art += stroke(f'M-8 {top}l5 4',INK,1.5)
    if stage!='anatomy':
        art += grit(-55,109,110,14,10)
    if high:
        for index in range(12):
            art += circle(-48+index*43%96,upper+6+(index*index*7+index*3)%(102-upper),3,COFFEE)
    if stage in ('rise','hold'):
        art += arrow(f'M-33 213V{lower-5}') + arrow(f'M33 213V{lower-5}')
    if stage=='rise':
        art += arrow('M3 283V139')+arrow('M-38 126V88')+arrow('M38 126V88')
    if stage=='hold':
        for top in range(146,292,19):
            art += circle(3,top,5,PAPER,BLUE)
    if stage=='return':
        art += arrow('M3 140V282')+arrow('M-37 28V82')+arrow('M37 28V82')
    return art


def cutaway(stage, labels, note):
    art = move(syphon(stage),275,6)
    for side,edge,top,title in labels:
        left = side=='left'
        art += stroke(f'M{275+edge} {top+6}H{160 if left else 400}',INK)
        art += label(84 if left else 477,top+13,title,20)
    states = {'rise':'加热　水沿长管上升','hold':'维持加热　气体沿管上行','return':'撤热　咖啡沿长管回流'}
    if stage in states:
        art += label(275,361,states[stage],21,RUST)
        return 378,art,note
    return 344,art,note


def setup():
    art = move(syphon('setup'),130,0,.85)
    art += label(379,48,'Technica 三杯壶',23)
    for index,(name,amount) in enumerate([('壶身刻度','3 杯'),('下壶热水','360 毫升'),('上壶咖啡粉','30 克')]):
        top = 75+index*62
        art += box(244,top,286,52,PAPER)+label(317,top+33,name,20)+label(457,top+33,amount,20,RUST)
    return 286,art,'按下壶刻度备水。图示为上壶就位、热水尚未升起时。'


def clog():
    items=[]
    for offset,title in [(0,'滤架居中'),(42,'边缘漏粉')]:
        art = stroke('M-105 36V108Q-105 135 -84 135H-16V200M105 36V108Q105 135 84 135H16V200',PINE,3)
        art += stroke(f'M{-39+offset} 127h78',INK,11)+stroke(f'M{-39+offset} 120h78',PAPER,5)
        art += grit(-90,76,180,41,13)
        if offset:
            art += arrow('M-26 116Q-9 127 -7 188')
        else:
            art += arrow('M0 137V188')
        items.append((art,title))
    return strip(items,'滤架要盖住管口。滤布堵塞会拖慢回流，滤架偏移则可能让粉绕过去。',249)


ILLUSTRATIONS = {
    'paths': paths,
    'mesh': mesh,
    'sediment': sediment,
    'parts': parts,
    'crust': lambda: strip([(french(81,True),'粉盖浮起'),(french(81),'颗粒下沉')],'拨开粉盖前后。滤网暂时停在液面上方。'),
    'press': lambda: strip([(french(81,True),'浸泡 4 分钟'),(french(144),'慢慢下压'),(vessel(0,187,COFFEE),'分杯')],'滤网下移时，咖啡穿过网孔来到上方。'),
    'wait': lambda: strip([(french(81,True),'第 4 分钟'),(french(81),'再等 5 至 8 分钟'),(french(96),'滤网停在液面')],'静置法靠沉降分走大部分咖啡粉。'),
    'wash': wash,
    'aero': apparatus,
    'seal': lambda: strip([(aero(0),'筒口敞开'),(aero(1),'插入密封头'),(aero(2),'轻压出液')],'同一个滤盖，筒口是否密封会改变下面的滴速。'),
    'resist': resistance,
    'practice': lambda: sequence('正放练习　14 克粉，210 克水',[('0:00','注水，轻搅，插入推杆'),('1:30','开始轻压'),('约 2:00','听到持续气声，停手')],'从水接触咖啡粉开始计时。图中时间为分、秒。'),
    'hoff': lambda: sequence('两种正放配方',[('Clear 入门','一勺粉略冒尖，水至 ④'),('开始下压','搅拌 10 秒后'),('霍夫曼','11 克粉，加水 200 克'),('开始下压','注完水后 2 分 30 秒')],'刻度指筒内高度，不等于固定的注水重量。按霍夫曼的文字配方，静置满 2 分钟时轻晃一次。'),
    'wac': lambda: sequence('2014 年世界爱乐压大赛',[('冠军前段','40 克，78 ℃'),('冠军后段','210 克，78 ℃'),('亚军前段','80 克，35 ℃'),('亚军后段','135 克，92 ℃')],'两份赛用配方均为正放、纸滤。复做时以所用型号的容量上限为准。'),
    'bypass': bypass,
    'cold': lambda: drinks('cold'),
    'iced': lambda: drinks('iced'),
    'nitro': lambda: drinks('nitro'),
    'grain': grain,
    'time': lambda: sequence('室温浸泡实验',[('两档烘焙','中烘焙、深烘焙'),('两档研磨','中等、粗'),('分时取样','测咖啡因与 3-CGA 浓度'),('约 400 分钟','两项浓度趋于稳定')],'约 400 分钟，即 6 小时 40 分钟，是室温实验的结果，并非冷藏浸泡的建议时长。'),
    'study': study,
    'taste': lambda: sequence('统一浓度和入口温度后',[('92 ℃ 组更强','苦味、酸味、橡胶味'),('4 ℃ 组更强','花香'),('甜味','三种水温之间差异不显著')],'温度指起始水温。合并各产地和烘焙程度比较，评分表示风味强度，不是喜好。'),
    'jar': lambda: strip([(jar(),'20:00　冷藏'),(vessel(0,190,COFFEE),'次日 10:00　过滤')],'从晚上八点到次日上午十点，持续冷藏浸泡 14 小时。'),
    'dilute': dilute,
    'anatomy': lambda: cutaway('anatomy',[('left',-70,32,'敞口上壶'),('right',40,124,'过滤器'),('left',-25,151,'密封圈'),('left',-91,195,'支架'),('right',12,176,'玻璃管'),('right',45,205,'气体'),('right',54,246,'下壶的水'),('left',-8,293,'挂钩')],'虹吸壶剖面。弹簧从滤架伸入长管，小钩扣在长管下端。'),
    'rise': lambda: cutaway('rise',[('left',-70,42,'通大气'),('right',58,114,'粉层'),('left',-25,151,'密封'),('right',3,184,'水向上流'),('left',-33,230,'下壶增压'),('right',56,263,'热水')],'加热。下壶的气体压着水面，热水穿过滤器，浸湿上壶的咖啡粉。'),
    'hold': lambda: cutaway('hold',[('left',-63,53,'上壶液面'),('right',55,96,'浸泡'),('right',6,198,'气泡上行'),('left',-12,291,'管口'),('right',21,300,'余水')],'维持加热。管口接近水面，部分气体沿管上行。'),
    'return': lambda: cutaway('return',[('left',-37,51,'大气压'),('right',43,124,'拦住湿粉'),('right',3,186,'咖啡回流'),('left',-33,216,'下壶降压'),('right',45,279,'咖啡液')],'撤热。水蒸气部分凝结，咖啡沿原来的管道回到下壶。'),
    'setup': setup,
    'timer': lambda: sequence('把加热和回流分开记',[('水升起','轻搅至粉全部浸湿'),('搅匀后','继续加热 40 至 60 秒'),('撤热','开始记录回流用时'),('回流结束','记下实际时间')],'这款壶先投粉。干粉在上壶等待的时间不算浸泡时间。'),
    'clog': clog,
}


def render(number, painter):
    height, art, note = painter()
    name = f'immersion{number}'
    marker = (f'<defs><marker id="{name}-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
              f'<path d="M0 0L6 3L0 6Z" fill="{RUST}"/></marker></defs>')
    art = art.replace('<clipPath id="', f'<clipPath id="{name}-')
    return plate(name,number,height,marker+art,note,chapter=11)


IMMERSION_PLATES = {'immersion_map': roadmap}
for number, (key, painter) in enumerate(ILLUSTRATIONS.items(),1):
    IMMERSION_PLATES['immersion_'+key] = partial(render,number,painter)
