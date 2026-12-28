from functools import partial
from math import cos, sin

from botanical import plate
from brewing import AMBER, BLUE, COFFEE, INK, WATER, arrow, circle, grit, shape, vessel
from pourover import GLASS, PAPER, SAND, move, oval
from roasting import PINE, RUST, box, label, stroke


DARK = '#49271c'
MILK = '#fffbed'
BRASS = '#ba824a'
LATTE = '#c98954'
STEEL = '#aac4bd'
PARTS = [
    ('一　认识意式浓缩', ['什么是意式浓缩', '意式咖啡机的结构', '压力、流量与粉饼', '意式浓缩表面的泡沫']),
    ('二　制作一杯浓缩咖啡', ['第一杯意式浓缩', '短萃、浓缩与长萃', '如何调整浓缩咖啡']),
    ('三　牛奶与奶泡', ['牛奶为什么能形成泡沫', '蒸汽打奶', '燕麦饮、豆乳与椰乳', '咖啡拉花']),
    ('四　意式咖啡饮品图鉴', ['浓缩与水', '浓缩与牛奶', '巧克力、奶油与冰淇淋', '咖啡馆里的杯型与配方']),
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
            art += (f'<a href="#chapter10-{count}" aria-label="10.{count} {topic}">'
                    + box(73,top,455,41,[PAPER,GLASS,'#f4dfc1','#e7ebcf'][index])
                    + label(124,top+28,f'10.{count}',21,RUST)
                    + label(177,top+28,topic,22,PINE,'start') + '</a>')
            top += 46
        top += 5
    return ('<figure id="espresso-map"><svg role="group" aria-label="第十章阅读导图" viewBox="0 0 560 884">'
            '<rect width="560" height="884" fill="#f6efdd"/>' + art +
            '</svg><figcaption>第十章阅读导图　从小杯里的咖啡泡沫，到奶缸里的细泡。</figcaption></figure>')


def panel(height, art, caption):
    return height, art, caption


def table(title, rows, widths, note):
    art = label(280,37,title,24)
    for index, row in enumerate(rows):
        top = 58+index*44
        art += box(12,top,536,41,[GLASS,PAPER,'#f6e3c5'][0 if not index else 1+index%2])
        start = 12
        for value, width in zip(row,widths,strict=True):
            art += label(start+width/2,top+28,value,20,RUST if index and start==12 else PINE)
            start += width
    return panel(top+61,art,note)


def gauge(left, top, angle=35):
    art = circle(left,top,42,STEEL,PINE) + circle(left,top,36,PAPER,INK)
    for tick in range(-120,121,30):
        art += f'<g transform="rotate({tick} {left} {top})">'+stroke(f'M{left} {top-30}v6',INK)+'</g>'
    art += f'<g transform="rotate({angle} {left} {top})">'+stroke(f'M{left} {top}v-29',RUST,4)+'</g>'
    return art + circle(left,top,5,PINE)


def head(handle=True):
    art = box(-84,0,168,37,STEEL) + box(-71,37,142,15,GLASS)
    if handle:
        art += stroke('M58 71H165',PINE,15) + stroke('M95 71H171',DARK,24)
    art += shape('M-70 54H70L58 105H-58Z',STEEL,PINE)
    art += shape('M-56 64H56L50 92H-50Z',COFFEE) + grit(-51,65,102,27,8)
    art += stroke('M-52 97H52M-61 46H61',INK,3)
    for left in range(-48,49,12):
        art += circle(left,46,2,PAPER) + circle(left,97,2,PAPER)
    return art


def compare():
    art = move(vessel(0,0,'#8f5030',91,1.2),147,183) + move(vessel(0,0,DARK,59,.82),409,183)
    art += stroke('M365 135h88',AMBER,8)
    for left, title, mass in [(147,'手冲 · 15 克粉','注入 240 克水'),(409,'浓缩 · 18 克粉','接取 36 克咖啡')]:
        art += label(left,34,title,23) + label(left,227,mass,22,RUST)
    return panel(255,art,'两份练习配方。手冲称入口的水，浓缩称出口的咖啡液，图中容器不按比例。')


def history():
    art = box(34,63,119,124,BRASS) + oval(94,64,59,16,SAND)
    art += box(41,117,105,63,WATER) + arrow('M94 85v27')
    art += stroke('M95 172H170V88',BLUE,6) + arrow('M170 110V73')
    art += box(228,61,106,128,GLASS) + stroke('M281 58L361 19',DARK,10)
    art += stroke('M281 65l-23 9 46 12 -46 12 46 12 -23 10',INK,4)
    art += box(233,120,96,12,PINE) + box(235,134,92,49,WATER) + arrow('M281 139v36')
    art += stroke('M380 127H535',BLUE,12) + circle(456,127,56,GLASS,PINE)
    for angle in range(0,360,60):
        art += f'<g transform="rotate({angle} 456 127)">'+stroke('M456 127q24 -11 10 -42',PINE,7)+'</g>'
    art += circle(456,127,10,BRASS) + arrow('M505 127h42')
    for left, name in [(95,'蒸汽压力'),(280,'弹簧与活塞'),(456,'电动泵')]:
        art += label(left,232,name,22)
    return panel(258,art,'三种加压方式。左图蒸汽压在水面上，中图活塞下行，右图用泵的符号表示送水。')


def machine():
    art = box(107,28,322,125,'url(#green)') + box(115,40,306,86,GLASS)
    art += gauge(188,82) + box(278,65,105,35,PINE)
    for left in [299,330,361]:
        art += circle(left,82,9,SAND)
    art += box(112,144,30,168,STEEL) + box(388,145,33,166,STEEL)
    art += move(head(),229,148,.68) + stroke('M408 145L451 196V268',PINE,10)
    art += stroke('M451 250v20',INK,15) + box(100,299,335,27,STEEL)
    art += move(vessel(0,0,COFFEE,50,.59),229,296) + stroke('M229 220v48',COFFEE,3)
    for path, left, top, word in [('M145 81H97',53,88,'压力表'),('M171 166H97',53,173,'冲煮头'),
                                  ('M190 201H97',53,208,'粉碗'),('M325 206V240H353',316,266,'手柄'),
                                  ('M455 224H504',501,208,'蒸汽棒'),('M438 311H480',511,318,'接水盘')]:
        art += stroke(path,INK,1.6) + label(left,top,word,20)
    return panel(348,art,'泵压式意式机正面。手柄前端作局部剖视，棕色为压实的咖啡粉。')


def pipes():
    art = box(15,97,91,120,GLASS) + box(22,138,77,71,WATER) + label(60,180,'水箱')
    art += stroke('M106 164H133M203 164H229V71H269M229 164V257H269',BLUE,5)
    art += circle(168,164,35,PAPER,PINE) + label(168,171,'泵')
    art += box(270,28,153,86,WATER) + label(346,78,'冲煮锅炉',22)
    art += box(270,163,153,133,PAPER) + box(274,227,145,65,WATER)
    art += label(346,192,'蒸汽',20,RUST) + label(346,265,'锅炉水',20)
    art += stroke('M423 71h73v38',BLUE,5) + arrow('M496 94v26') + label(496,147,'冲煮头',20)
    art += stroke('M423 201h73v40',RUST,5) + arrow('M496 219v34') + label(496,281,'蒸汽棒',20)
    art += label(143,70,'冲煮供水',20,BLUE) + label(140,229,'补水阀',20,BLUE)
    art += shape('M219 191L239 191L219 215L239 215Z',PAPER,BLUE)
    art += stroke('M175 220L219 204',INK,1.4) + arrow('M235 257H263') + arrow('M235 71H263')
    return panel(320,art,'共用一台泵的双锅炉示意。蓝绿管路走水，棕色管路走蒸汽。箭头表示各路开启时的流向，补水阀只在需要补水时打开。')


def heat():
    art = ''
    for left, title in [(143,'单锅炉 · 切换温度'),(414,'热交换 · 隔管传热')]:
        art += box(left-104,43,208,168,PAPER) + box(left-100,107,200,100,WATER)
        art += label(left,87,'蒸汽',22,RUST) + label(left,245,title,21)
        art += stroke(f'M{left+64} 75V16h41',RUST,5)
    art += stroke('M143 153H19',BLUE,6) + arrow('M63 153H14')
    art += label(120,187,'冲煮出水',19,BLUE) + label(412,187,'冲煮水管',19,BLUE)
    art += stroke('M283 174H330Q350 174 355 150T380 126H541',INK,16)
    art += stroke('M283 174H330Q350 174 355 150T380 126H541',PAPER,12)
    art += arrow('M470 126H539')
    return panel(273,art,'左侧按工作模式取热水或蒸汽。右侧白管内的冲煮水不与管外的锅炉水混合。')


def basket():
    art = ''
    for left, title in [(142,'单层粉碗'),(418,'双层加压粉碗')]:
        art += move(head(handle=False),left-6,27,.69)
        art += stroke(f'M{left-91} 139v31h182v-31',PINE,6)
        for offset in range(-72,73,24):
            art += circle(left+offset,170,5,PAPER)
            if left==142:
                art += stroke(f'M{left+offset} 178v32',COFFEE,3)
        art += label(left,267,title,22)
    art += stroke('M326 170Q334 207 409 207M427 207Q502 207 510 170',PINE,6)
    art += stroke('M418 202v32',COFFEE,4)
    art += label(280,124,'粉碗底部放大',18,INK)
    art += stroke('M164 59H223V35H242M150 82L222 74H242',INK,1.5)
    art += label(280,42,'分水网',19) + label(280,81,'粉饼',19)
    return panel(292,art,'上方是冲煮头、分水网和粉饼。下方放大粉碗底部，双层结构只画一种常见的出液方式。')


def pressure():
    art = gauge(136,90,43) + label(136,172,'水路上的压力',22) + label(136,214,'bar',25,RUST)
    art += box(309,127,198,56,STEEL) + box(358,137,100,36,PAPER) + label(408,163,'24.0 g',22)
    art += move(vessel(0,0,COFFEE,58,.78),408,125) + stroke('M408 15v59',COFFEE,4)
    art += label(408,216,'每秒增加几克',22)
    return panel(248,art,'左边测压力，右边称出液量。比较相邻两次称重，还要知道两次读数间隔多久。')


def pre():
    art = ''
    for index, title in enumerate(['刚开始进水','润湿粉饼','杯中见液']):
        left = 18+index*180
        art += box(left,56,162,100,SAND) + grit(left+3,61,156,90,13)
        art += f'<rect x="{left}" y="56" width="162" height="{[17,60,100][index]}" fill="#42211c" opacity=".52"/>'
        art += stroke(f'M{left} 49h162M{left} 158h162',PINE,5)
        for offset in [25,81,137]:
            art += stroke(f'M{left+offset} 13v29',BLUE,4)
        art += label(left+81,229,title,21)
    for left in [410,440,480,518]:
        art += oval(left,180,4,8,COFFEE)
    return panel(256,art,'预浸的简化剖面。深色表示已湿润的区域，实际水分不会沿一条水平线推进。')


def channel():
    art = ''
    for index, title in enumerate(['分布较均匀','右侧较疏松']):
        left = 24+index*275
        art += box(left,39,237,123,SAND)
        for row in range(7):
            for column in range(15):
                if not index or column<10 or (row+column)%3:
                    art += circle(left+11+column*15+row%2*4,50+row*16,6,COFFEE,INK)
        art += stroke(f'M{left} 32h237M{left} 169h237',PINE,5)
        for offset in range(5):
            start = left+23+47*offset
            end = left+160+offset*15 if index else start
            path = f'M{start} 11V35Q{end} 98 {end} 162V202'
            art += stroke(path,PAPER,6) + stroke(path,BLUE,3)
        art += label(left+119,243,title,22)
    return panel(271,art,'水流路径示意。粉面都很平，右图水流偏向阻力小的一侧。')


def bubbles(left, top, columns, rows, radius, colour=SAND):
    art = ''
    for row in range(rows):
        for column in range(columns):
            center = left+radius*(2*column+row%2)
            art += circle(center,top+row*1.8*radius,radius*(.7+.09*((row+column)%4)),colour,INK)
    return art


def crema():
    art = move(vessel(0,0,DARK,82,1.65),138,232)
    art += shape('M46 64H230L228 97H48Z',AMBER,'none')
    art += bubbles(55,69,14,3,6) + stroke('M191 77L312 53M177 158L312 182',INK)
    art += box(311,13,224,99,AMBER) + bubbles(330,32,7,3,14,PAPER)
    art += box(311,143,224,99,COFFEE)
    for index in range(24):
        art += circle(324+index*43%199,155+index*37%77,3+index%5,SAND if index%3 else DARK)
    art += label(139,268,'Crema 与咖啡液',21) + label(421,135,'气泡',19) + label(423,269,'油滴与细粉',21)
    return panel(294,art,'局部放大。上面是被薄液膜隔开的气泡，下面是分散在咖啡液里的油滴和细粉。两图放大倍数不同。')


def degas():
    art = ''
    for index, title in enumerate(['粉饼中','压力降低','浮向表面']):
        left = 17+index*182
        art += box(left,27,159,168,'#b77c50')
        if not index:
            art += grit(left+4,40,150,143,28)
        for offset in range(17-index*5):
            art += circle(left+17+offset*37%126,47+offset*51%132,3,PAPER)
        if index:
            for across, down in [(28,81),(54,111),(120,87),(105,133),(78,165)]:
                art += circle(left+across,down,5+index*3,PAPER,INK)
        art += label(left+79,237,title,21)
    art += bubbles(395,39,8,2,8) + arrow('M460 154V78')
    art += shape('M206 162L232 139L247 151L235 176Z',DARK)
    art += circle(239,142,6,PAPER,INK) + circle(250,131,8,PAPER,INK)
    return panel(262,art,'白点代表溶解的二氧化碳，圆圈代表气泡。中图深色小块示意一处可能形成气泡的细粉表面。')


def settle():
    art = ''
    for index, title in enumerate(['刚接完','静置片刻']):
        left = 140+index*280
        art += move(vessel(0,0,DARK,83 if index else 70,1.55),left,206)
        surface = 51 if not index else 64
        art += shape(f'M{left-85} {surface}h170v{47 if not index else 14}h-170Z',AMBER,'none')
        art += bubbles(left-80,59 if not index else 70,9 if not index else 10,3 if not index else 1,9 if not index else 8)
        for offset in range(5):
            art += stroke(f'M{left-88} {57+offset*26}h17',PAPER,3)
        art += label(left,247,title,23)
    return panel(275,art,'同一杯浓缩。泡沫层变薄，液体与泡沫的分界线上升。')


def recipe():
    return table('浓缩练习 · 单层双份粉碗',[
        ('项目','起点','记录方式'),('粉重','18 克','粉碗里的净重'),('出液量','36 克','移杯时的净重'),
        ('粉液比','1∶2','粉重比出液量'),('水温','93 ℃','冲煮设定值'),('压力','约 9 bar','冲煮水压'),
        ('时间','25 至 30 秒','启动至停泵')],[140,157,239],'第一次练习以液重为准，时间包含预浸。温度和压力仅供可调设备参考。')


def tamp():
    art = ''
    for index, title in enumerate(['落粉','布匀','压实']):
        left = 19+index*180
        top = [102,102,127][index]
        bed = f'M{left+5} {top}'+('q74 -84 148 0' if not index else 'h148')+'v'+str(190-top)+'h-148Z'
        art += shape(bed,COFFEE) + shape(bed,'url(#grain)')
        art += stroke(f'M{left} 68v126h158V68',PINE,5)
        art += label(left+79,235,title,21)
    art += box(386,101,144,25,STEEL) + box(435,36,46,65,COFFEE)
    art += arrow('M407 43v48') + arrow('M509 43v48')
    return panel(261,art,'粉碗剖面。先把粉摊到四周，再水平压实，清掉碗沿散粉。')


def clock():
    art = stroke('M56 114H504',BLUE,7)
    for left, title, time in [(56,'启动','0 秒'),(184,'首滴','8 秒'),(504,'停泵','28 秒')]:
        art += circle(left,114,9,RUST) + label(left,50,title,21) + label(left,88,time,20)
    art += stroke('M184 135v16H504v-16',INK) + label(344,183,'首滴至停泵 20 秒',21)
    art += stroke('M56 196v16H504v-16',INK) + label(280,245,'启动至停泵 28 秒',21)
    return panel(268,art,'计时示例。首滴前的 8 秒包括机器建立水压、润湿粉饼等过程，并不等于预浸设定时间。')


def length():
    art = ''
    for index, (name, mass) in enumerate([('短萃',27),('浓缩',36),('长萃',45)]):
        left = 96+index*184
        art += move(vessel(0,0,DARK,mass*2,1.25),left,165)
        art += label(left,206,f'{name} {mass} 克',21) + label(left,244,f'1∶{mass/18:g}',22,RUST)
    return panel(270,art,'三次试冲各用 18 克粉，液面表示出液量。图中的粉液比按质量计算，各店对短萃、长萃的划分未必相同。')


def dilution():
    return table('两杯成品各重 45 克',[
        ('做法','前 36 克','最后 9 克'),('移杯后兑水','浓缩','温水'),('继续萃取','浓缩','流出的咖啡液')],[182,150,204],
        '两份成品都重 45 克。后一杯多接了 9 克咖啡液，不能据此推断机器只多送了 9 克水。')


def adjust():
    return table('每次只改一项',[
        ('现象','先检查','下一次尝试'),('流得快、薄','实际粉重','磨细一点'),('几乎不流','装粉量、滤孔','磨粗一点'),
        ('忽快忽慢','称量与结块','统一布粉手法'),('只嫌太浓','搅匀再尝','加少量温水')],[160,175,201],
        '以同一台机器、同一包豆为前提。每次调整都按相同出液量比较。')


def fine():
    art = stroke('M72 51V230H510',PINE)
    art += label(102,34,'入杯萃取率',21) + label(112,263,'较粗') + label(476,263,'较细')
    art += stroke('M100 205Q262 93 487 53',BLUE,4) + label(373,49,'均匀流动模型',20,BLUE)
    art += stroke('M100 205Q302 51 482 173',RUST,4) + label(388,202,'试验趋势',20,RUST)
    return panel(285,art,'据卡梅伦等人的研究画出两种变化趋势，非原始数据。横向从粗到细，不对应磨豆机刻度。')


def milk():
    art = box(19,21,260,225,'#fff9e6')
    for left, top in [(71,69),(105,171),(222,55),(232,184)]:
        art += circle(left,top,31,'url(#gel)',INK) + circle(left-10,top-11,6,PAPER)
    for left, top in [(169,101),(163,202),(50,126),(246,122)]:
        for index in range(9):
            art += circle(left+10*cos(index*2.1),top+10*sin(index*2.1),6,BLUE)
        art += circle(left,top,7,STEEL)
    for left, top in [(59,217),(124,53),(192,146),(135,118)]:
        art += stroke(f'M{left} {top}q-9 -14 7 -8t2 -12t15 -4',RUST,3)
    for left, top in [(105,93),(58,189),(96,122),(165,32),(184,73),(59,111),(76,218),(166,133),
                      (211,136),(161,158),(251,102),(201,225),(39,161),(93,36),(230,128),(115,239)]:
        art += circle(left,top,2.8,INK)
    for row, (title, tone, radius) in enumerate([('乳脂球','#f2bc56',15),('酪蛋白胶束',BLUE,11),('乳清蛋白',RUST,6),('溶解的乳糖等',INK,3)]):
        top = 50+row*56
        if row==1:
            for across, down in [(-8,-6),(8,-5),(0,8)]:
                art += circle(327+across,top+down,6,BLUE)
            art += circle(327,top,7,STEEL)
        elif row==2:
            art += stroke('M316 161q-5 -14 9 -4t12 -6',RUST,3)
        else:
            art += circle(327,top,radius,tone)
        art += label(362,top+8,title,22,PINE,'start')
    return panel(267,art,'牛奶的微观组成。底色表示水相。乳脂球、胶束、蛋白质和小分子相差悬殊，未按比例绘制。')


def film():
    art = box(24,19,512,228,GLASS)
    for left in [178,382]:
        art += circle(left,131,96,PAPER,BLUE) + label(left,138,'空气',22)
        for index in range(28):
            art += f'<g transform="rotate({index*360/28} {left} 131)">' + stroke(f'M{left-7} 34q4 -9 9 0t9 -1',RUST,3) + '</g>'
    art += stroke('M280 128V252',INK,1.3) + label(280,279,'两泡之间的液膜',20)
    return panel(303,art,'两颗相邻气泡的局部示意。棕色短线是吸附在气液界面上的蛋白质，浅绿色为奶液。')


def temp():
    art = label(280,41,'试验中的打奶终温',23)
    art += box(56,99,450,29,PAPER) + box(236,99,90,29,'#89b397')
    for step in range(6):
        left = 56+step*90
        art += stroke(f'M{left} 94v41',INK) + label(left,169,f'{30+10*step} ℃',20)
    art += stroke('M236 91v-16h90v16',PINE) + label(280,219,'比较气泡分布、质地和稳定性',21)
    return panel(246,art,'绿色标出这项试验中巴氏杀菌奶发泡表现较好的 50 至 60 ℃ 区间，指奶温，不是蒸汽温度。')


def pitcher(left, top, nozzle, mode):
    art = stroke('M110 66Q190 36 146 124L118 148',PINE,10)
    art += shape('M-136 18L-105 37L-124 209Q-122 223 -98 223H107Q124 223 123 203L104 20',STEEL,PINE)
    art += shape('M-99 74H104L116 205Q116 215 101 215H-101Q-118 215 -116 205Z',MILK,'none')
    art += stroke('M-100 74H104',INK,2)
    if mode=='air':
        art += bubbles(-86,90,9,2,9,MILK)
        art += arrow('M-79 29Q-81 60 -55 80')
    if mode=='roll':
        art += bubbles(-88,83,15,2,6,MILK)
        art += arrow('M-62 125C-105 183 -40 211 46 188')
        art += arrow('M56 185Q107 144 58 103')
        art += arrow('M51 98Q3 82 -30 116')
    art += stroke(f'M17 -6L-49 {nozzle}',PINE,15) + stroke(f'M15 -4L-50 {nozzle-5}',STEEL,7)
    art += circle(-49,nozzle,7,INK,PINE)
    return move(art,left,top)


def steaming(mode):
    depth, heading, word, note = {
        'steam':(107,'准备 · 先浸入','喷孔在奶面下','奶缸侧剖面。开汽前先把喷孔浸入奶中。喷头偏离缸心，具体角度随喷孔方向调整。'),
        'air':(79,'进气 · 略降缸','空气从表面卷入','奶缸略降，喷孔靠近奶面。箭头表示空气进入奶液的方向。'),
        'roll':(112,'翻滚 · 稍抬缸','让奶液上下循环','喷孔浸得稍深，停止持续进气。箭头示意奶液翻动，实际流向随蒸汽棒角度而变。')
    }[mode]
    art = pitcher(159,32,depth,mode) + label(432,65,heading,23)
    art += stroke(f'M119 {32+depth}L310 164H346',INK,1.3)
    art += label(445,172,word,20) + label(431,227,'棕点为喷孔',19,RUST)
    return panel(279,art,note)


def finish():
    art = ''
    for index, (title, note) in enumerate([('关汽','再移缸'),('清洁','擦净、排汽'),('旋匀','及时倒奶')]):
        left = 97+index*183
        if not index:
            art += circle(left,101,64,STEEL,PINE) + circle(left,101,42,PAPER,INK)
            art += stroke(f'M{left} 101v-36',RUST,7)
        elif index==1:
            art += stroke('M290 28L258 127',PINE,13) + box(216,133,126,36,STEEL)
            for offset in range(4):
                art += stroke(f'M{230+offset*33} 141v20',PINE,4)
        else:
            art += circle(left,101,70,GLASS,PINE) + circle(left,101,59,MILK)
            art += arrow(f'M{left} 59a42 42 0 1 1 -36 20')
        art += label(left,214,title,24) + label(left,251,note,20,RUST)
    return panel(276,art,'先关蒸汽，再移缸。清洁时喷口朝接水盘，排汽前移开湿布和手。')


def plant():
    art = ''
    for index, word in enumerate(['燕麦饮','豆乳','椰乳饮料']):
        left = 92+index*186
        art += shape(f'M{left-60} 75l25 -40h70l25 40v125h-120Z',PAPER)
        art += box(left-37,23,74,13,STEEL) + stroke(f'M{left-60} 75h120',INK)
        art += circle(left,136,46,[SAND,GLASS,'#e7d6b8'][index])
        if not index:
            for offset in range(-1,2):
                art += oval(left+offset*19,136,7,26,'url(#shell)')
        elif index==1:
            for across, down in [(-14,-14),(18,-4),(-7,17)]:
                art += oval(left+across,136+down,15,12,'url(#seed)')
        else:
            art += circle(left,136,32,COFFEE) + circle(left,136,25,MILK) + circle(left,136,13,SAND)
        art += label(left,242,word,22)
    return panel(269,art,'植物饮的原料示意。比较同类产品，还要看配料表和营养成分表。')


def planttest():
    art = move(vessel(0,0,MILK,75,1.45),136,211)
    art += move(vessel(0,0,LATTE,91,1.45),418,211)
    art += bubbles(68,90,9,1,8,PAPER) + bubbles(350,67,9,1,8,PAPER)
    for index in range(19):
        art += oval(356+index*33%120,98+index*43%97,4+index%4,2+index%3,SAND,'none')
    art += label(136,254,'植物饮') + label(418,254,'植物饮加浓缩')
    return panel(277,art,'右杯画出一种可能的絮凝现象。泡沫在表面，絮片分散在液体中。')


def heart_mark(left, top, scale):
    return move(shape('M0 37C-14 18 -47 6 -38 -18Q-29 -46 0 -23Q29 -46 38 -18C47 6 14 18 0 37Z',MILK,'none'),left,top,scale)


def heart():
    art = ''
    for index, title in enumerate(['铺底','浮白','推开','收尾']):
        left = 72+index*138
        height = [19,65,65,20][index]
        art += shape(f'M{left-54} 105h108q-10 59 -54 59t-54 -59Z',LATTE)
        art += shape(f'M{left-56} {height}l45 16 -19 20h-26Z',STEEL)
        art += stroke(f'M{left-11} {height+17}V113',INK,7 if index in (0,3) else 12)
        art += stroke(f'M{left-11} {height+17}V113',MILK,4 if index in (0,3) else 9)
        art += circle(left,235,56,PAPER,INK) + circle(left,235,49,LATTE)
        if index in (1,2):
            art += circle(left,235,13 if index==1 else 33,MILK)
        if index==3:
            art += heart_mark(left,235,1) + arrow(f'M{left} 210v59')
        art += label(left,329,title,22)
    return panel(353,art,'上排看缸嘴离液面的高度，下排看杯面。图上方靠近持缸的手，最后一笔从近侧走向远侧。')


def patterns():
    art = ''
    for index, title in enumerate(['郁金香','叶形','玫瑰']):
        left = 98+182*index
        art += circle(left,114,86,PAPER,INK) + circle(left,114,76,LATTE)
        if not index:
            for offset in range(3):
                art += heart_mark(left,135-offset*21,1.43-.29*offset)
                if offset<2:
                    art += oval(left,100-offset*18,48-offset*10,29,LATTE,'none')
            art += stroke(f'M{left} 73v98',PAPER,3)
        elif index==1:
            for offset in range(6):
                top = 151-offset*14
                width = 61-offset*7
                for sign in [-1,1]:
                    art += shape(f'M{left} {top}q{width*sign} -9 {width*sign} -29q{11*sign} 23 {-width*sign} 39Z',MILK,'none')
            art += stroke(f'M{left} 64v109',MILK,4)
        else:
            for offset in range(7):
                radius = 15+offset*7
                art += f'<g transform="rotate({offset*137} {left} 114)">' + stroke(f'M{left-radius} 114q{radius} {-radius*1.7} {radius*2} 0',MILK,7) + '</g>'
            art += circle(left,114,8,MILK)
        art += label(left,244,title,22)
    return panel(266,art,'杯面图样示意。郁金香靠分次推入，叶形靠连续摆动，玫瑰可由多道短弧叠成。')


def glass(style):
    tone, foam, height = {
        'water':('#99522d','#996140',168),
        'black':('#99522d',AMBER,168), 'spot':(DARK,AMBER,105),
        'striped':('#e7bf83',MILK,201), 'cortado':('#aa6637','#f6deb1',133),
        'flat':('#af7042','#b87741',154), 'cappuccino':('#ad6a3f',MILK,166),
        'latte':('#d39b65','#e5b57c',202), 'mocha':('#81442b','#d3a078',183),
        'panna':(DARK,AMBER,96), 'affogato':('#673421','#784830',97)
    }[style]
    thick = style in ('cappuccino','striped')
    art = oval(0,9,137,13,'#d9c7a3','none') + oval(0,0,128,13,PAPER,INK)
    art += oval(0,0,105,8,SAND,INK)
    if style not in ('latte','striped','cortado','affogato'):
        handle = f'M85 {-height+23}C169 {-height-11} 137 -29 70 -30'
        art += stroke(handle,INK,19) + stroke(handle,PAPER,14)
    art += shape(f'M-96 {-height}L-77 -6Q0 14 77 -6L96 {-height}Z',GLASS)
    art += shape(f'M-88 {-height+9}L-71 -12Q0 4 71 -12L88 {-height+9}Z',tone,'none')
    art += '<g opacity=".29">' + shape(f'M-88 {-height+9}L-71 -12Q0 4 71 -12L88 {-height+9}Z','url(#grain)','none') + '</g>'
    if style=='striped':
        art += ('<defs><linearGradient id="drink-blend" x1="0" y1="0" x2="0" y2="1">'
                '<stop stop-color="#995832"/><stop offset=".32" stop-color="#ad6639"/>'
                '<stop offset=".63" stop-color="#e0b780"/><stop offset="1" stop-color="#f5debb"/>'
                '</linearGradient></defs>')
        art += shape('M-85 -170H85L71 -12Q0 4 -71 -12Z','url(#blend)','none')
    depth = 43 if thick else 14
    art += shape(f'M-88 {-height+9}H88L83 {-height+depth}Q0 {-height+depth+27} -83 {-height+depth}Z',foam,'none')
    art += oval(0,-height,96,22,PAPER,INK) + oval(0,-height+3,88,17,foam,'none')
    art += stroke(f'M-72 {-height+42}L-61 -25','#f5e0bc',3)
    if style in ('flat','latte'):
        art += f'<g transform="translate(0 {-height+2}) scale(1 .29)">' + heart_mark(0,0,1.29) + '</g>'
    elif style=='spot':
        art += oval(2,-height,38,12,MILK,'none') + oval(4,-height-5,22,11,MILK,'none')
    elif style=='striped':
        art += oval(0,-height+3,19,6,COFFEE,'none')
    elif style=='mocha':
        for offset in range(4):
            art += stroke(f'M{-62+offset*28} {-height+11}l30 -16',DARK,4)
    elif style=='panna':
        for offset in range(5):
            art += oval(6*sin(offset),-height-offset*13,67-offset*12,16,'#fff7df','#d0b98f')
        art += shape('M-13 -150Q10 -174 -2 -187Q24 -171 14 -146Z',MILK,'#d0b98f')
    elif style=='affogato':
        art += circle(0,-125,62,'url(#shell)',INK) + circle(0,-125,60,'url(#grain)')
        art += shape('M-57 -143Q-15 -161 56 -147Q21 -145 21 -103T4 -91Q-10 -152 -48 -119Z',COFFEE,'none')
        art += oval(0,-83,74,12,'#9c5e35','none') + oval(-8,-82,46,9,'#dfb783','none')
    return art


def pair():
    art = ''
    for left, depth, title in [(141,19,'薄泡'),(419,60,'厚泡')]:
        art += stroke(f'M{left-85} 32v191h170V32',PINE,4)
        art += box(left-81,53,162,166,LATTE)
        art += box(left-81,53,162,depth,MILK)
        art += label(left,267,title,22)
    art += stroke('M228 53H332',INK,1.5)
    return panel(292,art,'同样的杯子，浓缩等量，倒到同一高度。若右杯混入的空气更多，实际装下的牛奶更少。泡沫边界仅作示意。')


def twins(left, right, title, subtitle, note):
    art = move(glass(left),142,222,.9) + move(glass(right),416,222,.9)
    art += label(142,278,title,22) + label(416,278,subtitle,22)
    return panel(302,art,note)


def portrait(name):
    title, items, note = {
        'cortado':('Cortado',['浓缩','少量热牛奶'],'小杯中的浓缩与热奶已经混匀，表面留一层薄泡。'),
        'flat':('Flat White',['浓缩','带细泡的热奶'],'澳白。拉花只留在表面，奶液和咖啡已经混合。'),
        'cappuccino':('Cappuccino',['浓缩','热牛奶','较厚的奶泡'],'卡布奇诺。泡沫和下方的奶咖之间没有整齐的分界。'),
        'latte':('Caffè Latte',['浓缩','较多热牛奶','薄奶泡'],'热拿铁。图中高玻璃杯是常见盛法之一，也可用瓷杯。'),
        'mocha':('Caffè Mocha',['浓缩','巧克力','热牛奶'],'摩卡。巧克力融入咖啡，杯面另淋少量巧克力酱。'),
        'panna':('Con Panna',['浓缩','打发奶油'],'康宝蓝。浓缩上方是能保持形状的打发奶油。'),
        'affogato':('Affogato',['冰淇淋','热浓缩'],'阿芙佳朵。冰淇淋表面沾上咖啡，杯底已有融化的部分。')
    }[name]
    art = move(glass(name),152,263,1.07)
    art += label(424,65,title,27,RUST) + stroke('M313 88H538','#ba986e',1.5)
    for index, item in enumerate(items):
        top = 131+index*51
        art += circle(323,top-7,4,BRASS) + label(347,top,item,22,PINE,'start')
    return panel(303,art,note)


def menu():
    art = ''
    for left, title, size, volume in [(145,'拿铁','Grande','16 fl oz'),(416,'澳白','Tall','12 fl oz')]:
        art += box(left-119,25,238,207,PAPER)
        art += label(left,73,title,24) + stroke(f'M{left-98} 96h196',INK,1.5)
        art += label(left,143,size,27,RUST) + label(left,196,volume,25)
    return panel(257,art,'美国星巴克两张热饮营养页标出的杯型。这里比较标称容量，不能由杯量推算浓缩份数。')


def taste():
    art = label(280,40,'同一份浓缩 · 每杯各取 18 克',23)
    for index, mass in enumerate([72,108]):
        top = 75+index*86
        art += label(45,top+34,'甲乙'[index],22)
        art += box(77,top,63,53,COFFEE) + label(109,top+34,'18',21,MILK)
        art += box(141,top,mass*3.5,53,SAND) + label(141+mass*1.75,top+34,f'{mass} 克奶',21)
    art += label(280,261,'棕色为浓缩，浅色为加入的热牛奶',20)
    return panel(286,art,'按质量比较，甲杯共 90 克，乙杯共 126 克。条形长度表示质量，与液面高度无关。')


def render(number, draw):
    height, content, caption = draw()
    marker = (f'<defs><marker id="espresso{number}-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
              f'<path d="M0 0L6 3L0 6Z" fill="{RUST}"/></marker></defs>')
    content = content.replace('id="drink-blend"', f'id="espresso{number}-blend"')
    return plate(f'espresso{number}',number,height,marker+content,caption,chapter=10)


ILLUSTRATIONS = {
    'compare': compare,
    'history': history,
    'machine': machine,
    'pipes': pipes,
    'heat': heat,
    'basket': basket,
    'pressure': pressure,
    'pre': pre,
    'channel': channel,
    'crema': crema,
    'degas': degas,
    'settle': settle,
    'recipe': recipe,
    'tamp': tamp,
    'clock': clock,
    'length': length,
    'dilution': dilution,
    'adjust': adjust,
    'fine': fine,
    'milk': milk,
    'film': film,
    'temp': temp,
    'steam': lambda: steaming('steam'),
    'air': lambda: steaming('air'),
    'roll': lambda: steaming('roll'),
    'finish': finish,
    'plant': plant,
    'planttest': planttest,
    'heart': heart,
    'patterns': patterns,
    'black': lambda: twins('water','black','浓缩加水','水面接浓缩','美式和长黑的两种常见做法。表面泡沫多少还受倒法、豆子和静置时间影响。'),
    'pair': pair,
    'macchiato': lambda: twins('spot','striped','浓缩玛奇朵','拿铁玛奇朵','右杯刚倒入浓缩，尚未搅匀。图中条带会随流动和时间改变。'),
    'cortado': lambda: portrait('cortado'),
    'flat': lambda: portrait('flat'),
    'cappuccino': lambda: portrait('cappuccino'),
    'latte': lambda: portrait('latte'),
    'mocha': lambda: portrait('mocha'),
    'panna': lambda: portrait('panna'),
    'affogato': lambda: portrait('affogato'),
    'menu': menu,
    'taste': taste,
}


ESPRESSO_PLATES = {'espresso_map': roadmap}
for order, (key, painter) in enumerate(ILLUSTRATIONS.items(),1):
    ESPRESSO_PLATES['espresso_'+key] = partial(render, order, painter)
