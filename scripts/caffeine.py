from functools import partial
from math import cos, pi, sin

from botanical import plate
from brewing import AMBER, BLUE, COFFEE, INK, WATER, arrow, circle, shape
from instant import GOLD, METAL, column, jar
from pourover import GLASS, PAPER, SAND, move, oval
from roasting import PINE, RUST, bean, box, label, stroke


ROSE = '#de9982'
GREEN = '#82955a'
PARTS = [
    ('一　咖啡因与一杯咖啡', ['认识咖啡因', '一杯咖啡里有多少咖啡因', '常见饮品的咖啡因图鉴']),
    ('二　咖啡因在人体内的旅程', ['从胃肠道到大脑', '人为什么会感到困倦', '咖啡因为什么能够提神', '肝脏如何代谢咖啡因', '咖啡因的半衰期']),
    ('三　咖啡因、睡眠与日常生活', ['咖啡因的个体差异', '下午的咖啡与夜晚的睡眠', '咖啡因对身体的其他影响', '咖啡因与运动表现']),
    ('四　剂量、耐受与低因咖啡', ['耐受、依赖与戒断', '一天可以摄入多少咖啡因', '低因咖啡是怎样制成的']),
    ('五　咖啡与健康', ['喝咖啡有益健康吗', '如何读懂一项咖啡研究', '记录自己的咖啡习惯']),
]


def roadmap():
    art = ''
    count = 0
    top = 4
    for index, (title, topics) in enumerate(PARTS):
        art += label(272,top+28,title,25)
        top += 36
        art += stroke(f'M32 {top+19}v{(len(topics)-1)*41}',INK)
        for topic in topics:
            count += 1
            art += circle(32,top+19,6,RUST)+stroke(f'M38 {top+19}H55',INK)
            art += (f'<a href="#chapter14-{count}">' + box(55,top,476,37,[PAPER,GLASS,SAND,'#e7ebcf','#f4ded0'][index])
                    + label(106,top+26,f'14.{count}',22,RUST)+label(152,top+26,topic,22,PINE,'start')+'</a>')
            top += 41
    return (f'<figure id="caf-map"><svg role="group" aria-label="第十四章阅读导图" viewBox="0 0 560 {top+8}">'
            f'<rect width="560" height="{top+8}" fill="#f6efdd"/>{art}</svg>'
            '<figcaption>第十四章阅读导图　从杯中含量到人体反应。</figcaption></figure>')


def card(rows, note):
    art = ''
    for index,(heading,detail) in enumerate(rows):
        top = 14+index*61
        art += box(14,top,532,54,[PAPER,GLASS][index%2])
        art += label(100,top+35,heading,21,RUST)+label(193,top+35,detail,21,PINE,'start')
    return top+69,art,note


def gallery(items,note):
    art = ''
    size = 540/len(items)
    for index,(heading,icon) in enumerate(items):
        center = 10+size*(index+.5)
        art += move(icon,center,94,min(1.32,size/154))+label(center,205,heading,21)
    return 231,art,note


def cup(tint=COFFEE):
    art = oval(0,47,78,14,PAPER)+oval(0,45,52,7,SAND)
    art += oval(56,4,22,21,PAPER)+oval(55,4,15,12,'#f6efdd')
    art += shape('M-58 -22Q-53 50 -6 45H6Q53 50 58 -22Z',PAPER)
    art += shape('M-54 -15Q-44 38 -16 40Q-35 13 -33 -12Z',SAND,SAND)
    return art+oval(0,-22,58,14,PAPER)+oval(0,-20,51,10,tint)


def opening(last=False):
    if not last:
        art = move(cup(),280,58,.77)+arrow('M231 99L151 150')+arrow('M329 99L409 150')
        art += move(cup('#814628'),147,191,1.15)+move(cup('#dca56a'),413,191,1.15)
        art += label(147,299,'半份浓缩＋水',24)+label(413,299,'半份浓缩＋牛奶',24)
        return 324,art,'把搅匀的浓缩等分，两杯里的咖啡因一样多。'
    art = oval(274,269,207,17,SAND,SAND)
    art += move(cup(),266,182,1.8)
    for offset in [218,265,312]:
        art += stroke(f'M{offset} 115c-49 -43 46 -42 0 -94','#b09b7b',2)
    art += bean(98,227,5,.52,-30)+bean(127,262,4,.41,63)+bean(431,252,6,.47,36)
    return 328,art,'一杯咖啡。'


def purine(adenosine=False):
    art = stroke('M157 130L212 225H322L377 130L322 35H212ZM322 35L404 12L468 92L425 161L377 130',PINE,3)
    art += stroke('M316 49L363 129',PINE,3)
    if adenosine:
        art += stroke('M171 131L220 47M219 213H320M409 29L454 88M212 35V-18M425 161L454 205',PINE,3)
        art += label(212,-24,'NH₂',31,RUST)+label(473,241,'核糖',34,RUST)
    else:
        art += stroke('M455 92L417 150M205 225V281M219 225V281M205 35V8M219 35V8',PINE,3)
        art += stroke('M157 130H85M322 225L352 271M404 12L430 -34',RUST,3)
        art += label(212,-1,'O',27)+label(212,309,'O',27)
        art += label(53,139,'H₃C',26,RUST)+label(375,296,'CH₃',26,RUST)+label(451,-39,'CH₃',26,RUST)
    for left,top in [(157,130),(322,225),(404,12),(425,161)]:
        art += circle(left,top,16,PAPER)+label(left,top+9,'N',26)
    return art


def molecule():
    art = purine()
    for left,top,name in [(147,104,'1'),(299,214,'3'),(376,0,'7')]:
        art += label(left,top,name,23,BLUE)
    return 333,move(art,75,61,.82),'咖啡因 C₈H₁₀N₄O₂。红褐色标出三个甲基，数字为相连氮原子的位次。'


def drink(key):
    if key=='structure':
        return molecule()
    if key=='plants':
        leaf = shape('M-51 53Q-60 -37 49 -57Q56 32 -51 53Z',GREEN)
        leaf += stroke('M-59 62L42 -49M-33 35L-32 -9M-14 15V-28M0 0L35 -8M-21 23L19 17',PAPER)
        pod = oval(0,0,39,64,GOLD)
        for width in (14,27):
            pod += oval(0,0,width,61,'none')
        return gallery([('咖啡 · 种子',bean(0,0,3,1.1,22)),('茶 · 叶片',leaf),('可可 · 果实',pod)],
                       '咖啡豆和可可豆都是种子。可可果里还有许多粒可可豆。')
    if key=='pour':
        return gallery([('原来的一份',move(cup(),0,0,.84)),('加水后喝完',jar('weak')),('只喝一半',move(jar('weak'),0,20,.68))],
                       '前两份的咖啡因总量相同。第三份表示只喝下稀释后的一半。')
    if key=='sample':
        art = ''
        for row,num in enumerate([1,6]):
            art += label(89,69+row*86,['最低一份','最高一份'][row])
            for col in range(num):
                art += circle(189+col*58,62+row*86,20,[BLUE,RUST][row])
        return 208,art,'以咖啡因含量最低的那份为一圆，最高的那份约合六圆。'
    if key in ('serving','other','instant'):
        groups = {
            'serving':[('意式浓缩',60,80),('过滤咖啡',200,90),('红茶',220,50)],
            'other':[('可乐',355,40),('能量饮料',250,80),('黑巧克力',50,25),('牛奶巧克力',50,10)],
            'instant':[('普通速溶',237,106),('低因速溶',237,5),('低因研磨咖啡',237,3)]}
        art = label(92,37,'一份')+label(296,37,'每份毫克数')+label(472,37,'每 100 毫升')
        for index,(name,volume,dose) in enumerate(groups[key]):
            top = 58+index*65
            solid = '巧克力' in name
            amount = '76～106' if key=='instant' and not index else str(dose)
            per = '32～45' if amount=='76～106' else str(round(100*dose/volume))
            art += label(92,top+18,name)+label(92,top+43,str(volume)+(' 克' if solid else ' 毫升'),18,INK)
            art += box(174,top+5,229,34,PAPER)+box(174,top+5,dose*2,34,SAND)
            art += label(290,top+30,amount,22,COFFEE)+label(470,top+30,'—' if solid else per)
        return top+62,art,('加拿大卫生部参考份量。横条按范围上端绘制。' if key=='instant' else
                           '欧洲食品安全局的近似值。横条按每份总量绘制，右列单位为毫克。')
    if key=='shenzhen':
        art = ''
        for index,(name,value) in enumerate([('冰拿铁均值',356.8),('冰美式均值',429.9)]):
            top = index*76+33
            art += label(86,top+29,name)+box(161,top,value*.64,43,[AMBER,COFFEE][index])
            art += label(481,top+30,str(value),24)
        return 187,art,'各 12 款的平均浓度，单位为毫克每公斤，不是每杯的总量。'
    raise KeyError(key)


def anatomy():
    art = shape('M242 110C203 57 236 15 281 15S353 64 315 109L318 135Q398 142 392 205L372 390H187L167 205Q162 142 241 135Z',PAPER)
    art += shape('M244 68C223 39 266 17 279 30C310 13 350 56 314 73Q282 88 244 68Z',ROSE)
    art += stroke('M251 60Q263 38 278 49T310 44M269 70Q273 47 302 62',RUST)
    art += stroke('M276 93V217Q303 218 306 239',INK,10)+stroke('M276 93V217Q303 218 306 239',SAND,6)
    art += shape('M290 224C296 196 349 203 348 235C347 283 297 277 283 256Q310 252 290 224Z',ROSE)
    art += shape('M200 233Q204 194 293 214Q296 244 213 265Z',RUST)
    art += shape('M277 177C242 148 257 128 280 150C309 123 326 164 277 193Z','#ae4d35')
    art += stroke('M296 147Q323 105 300 76M222 216Q205 165 266 164',RUST,4)
    art += arrow('M223 181Q235 164 260 164')+arrow('M309 106L301 79')
    gut = 'M288 260Q235 263 228 284H319Q340 294 318 305H235Q211 315 236 326H318Q332 341 313 348H243'
    art += stroke(gut,INK,19)+stroke(gut,'#ecc5a0',14)+stroke('M236 311Q191 297 234 241',BLUE,5)
    art += arrow('M219 286Q215 273 224 259')
    for left,top,stop,title in [(245,54,109,'大脑'),(260,153,109,'心脏'),(221,230,109,'肝脏'),(217,283,109,'门静脉'),(276,115,449,'食管'),(326,227,449,'胃'),(313,327,449,'小肠')]:
        art += stroke(f'M{left} {top}H{stop}',INK)+circle(left,top,4,INK)+label(63 if stop<200 else 498,top+7,title)
    return 410,art,'箭头示意血流方向。小肠吸收的咖啡因经门静脉先到肝脏。图中省去肺循环等环节。'


def receptor(occupied):
    art = box(-102,-17,204,35,WATER)
    art += shape('M-51 -51H-24V-32Q0 -5 24 -32V-51H51L30 41H-33Z',BLUE)
    if occupied:
        art += shape('M-21 -54L0 -66L21 -54V-35L0 -22L-21 -35Z',RUST)
    else:
        art += circle(0,-42,20,GOLD,INK)+arrow('M0 44V70')
    return art


def line(points,colour=BLUE,width=3):
    return stroke('M'+'L'.join(f'{left:.2f} {top:.2f}' for left,top in points),colour,width)


def kinetics(key):
    stacked = key=='sum'
    art = label(40,26,'毫克',19)
    for amount in [0,50,100,150] if stacked else [0,25,50,75,100]:
        level = 236-amount*(1.2 if stacked else 1.8)
        art += stroke(f'M68 {level}H527','#cab99b',1)+label(31,level+6,str(amount),19,INK)
    art += stroke('M68 46V236H527',PINE)
    for hour in range(0,21,5):
        name = str(hour) if key=='rates' else f'{(hour+(8 if stacked else 15))%24:02}:00'
        art += label(68+22*hour,268,name,19)
    if stacked:
        art += line([(68+step*2.2,236-120*2**(-step/50)) for step in range(201)],BLUE)
        art += line([(178,176)]+[(68+step*2.2,236-180*2**(-(step-50)/50)) for step in range(50,201)],RUST)
        art += label(322,48,'13:00 再加 100 毫克',20,RUST)
        return 287,art,'蓝线只算早晨的一份，红线是两份合计。横轴跨过午夜。'
    for duration,tint in ([(3,BLUE),(5,RUST),(8,PINE)] if key=='rates' else [(5,RUST)]):
        art += line([(68+step*2.2,236-180*2**(-step/(10*duration))) for step in range(201)],tint,3)
        if key=='rates':
            art += label({3:220,5:345,8:465}[duration],41,f'{duration} 小时',22,tint)
        else:
            for hour in (0,5,10,15,20):
                amount = 100*2**(-hour/5)
                art += circle(68+hour*22,236-amount*1.8,5,COFFEE)
                art += label(91+hour*22,{0:38,5:128,10:173,15:181,20:216}[hour],f'{amount:g}',18,COFFEE)
    return 288,art,('横轴为经过的小时数。三条曲线只改变半衰期。' if key=='rates' else '从 15:00 到次日 11:00，每过五小时，剩余量减半。')


def human(key):
    if key=='body':
        return anatomy()
    if key=='peak':
        art = stroke('M58 52V211H524',PINE)+stroke('M58 211C97 193 104 58 182 58S358 162 517 181',RUST,4)
        art += label(109,34,'血浆浓度')+circle(182,58,6,COFFEE)+label(251,57,'峰值')
        art += label(126,158,'吸收中',19)+label(356,100,'浓度逐渐下降',19)+label(466,244,'时间 →')
        return 266,art,'单次口服后的浓度变化示意，不对应某个受试者的血样。'
    if key=='barrier':
        art = label(81,44,'血液')+label(105,227,'脑组织一侧')
        for left in [24,196,368]:
            art += box(left,89,171,73,WATER)+oval(left+45,125,23,13,BLUE)
            if left>24:
                art += stroke(f'M{left} 90v70',INK,7)
        for top in (38,66,118,182,211):
            art += circle(318,top,8,RUST)
        art += arrow('M341 47V206')+label(245,42,'咖啡因',19,RUST)
        art += label(449,217,'紧密连接',20)+stroke('M390 203L368 153',INK)
        return 249,art,'红点表示咖啡因。箭头穿过内皮细胞，右侧标出相邻细胞间的紧密连接。'
    if key=='process':
        art = box(362,12,167,241,GLASS)+label(218,46,'清醒')+label(447,46,'睡眠')
        art += stroke('M37 137H524M37 254H524',INK)
        art += stroke('M37 127Q145 51 362 51Q380 108 523 129',RUST,4)+label(152,119,'睡眠压力',21,RUST)
        art += line([(37+index*2,201-35*cos((index-130)*pi/121.5)) for index in range(244)],BLUE)
        art += label(239,235,'节律性促醒信号',20,BLUE)+label(97,282,'早晨')+label(358,282,'夜间')+label(484,282,'次晨')
        return 306,art,'两条曲线各看起伏，不共用纵轴。示意作息规律的一天。'
    if key=='atp':
        art = ''
        for index,name in enumerate(['ATP','ADP','AMP','腺苷']):
            mid = 74+index*137
            art += box(mid-51,74,102,52,GLASS)+label(mid,108,'腺苷',22)
            for count in range(3-index):
                art += circle(mid-32+32*count,54,15,AMBER)+label(mid-32+32*count,61,'P',19,PAPER)
            if index:
                art += arrow(f'M{mid-84} 100h28')
            art += label(mid,172,name,23)
        return 202,art,'胞外 ATP 生成腺苷的一条路径。每个 P 代表一个磷酸基团。'
    if key=='binding':
        art = move(receptor(False),139,126)+move(receptor(True),418,126)
        art += label(139,36,'腺苷',23,INK)+label(418,36,'咖啡因',23,RUST)
        art += label(139,238,'受体被激活')+label(418,238,'未激活受体')
        return 267,art,'金色圆形代表腺苷，红褐色六边形代表咖啡因。箭头表示受体激活后传递信号。'
    if key=='sites':
        return card([('A₁','在许多神经末梢调节递质释放'),('A₂A','在纹状体部分神经元上很丰富'),('D₂','响应多巴胺，信号可与 A₂A 交互')],
                    '咖啡因直接拮抗前两类受体。第三种受体的配体是多巴胺。')
    if key=='mouse':
        art = oval(241,126,124,65,METAL)+shape('M305 69Q389 59 443 147L312 182Z',METAL)
        art += stroke('M131 106C62 70 4 162 71 189',INK,5)+circle(328,77,39,ROSE,INK)
        art += circle(393,121,7,PINE)+circle(441,147,6,RUST)
        for top in (135,148,161):
            art += stroke(f'M420 147L495 {top}',INK)
        art += label(270,232,'改变受体表达，观察清醒时间')
        return 263,art,'动物实验可以限定脑区，实验结果不能直接换算成人的睡眠时长。'
    if key=='release':
        art = move(purine(),10,47,.52)+move(purine(True),250,47,.54)
        art += label(150,243,'咖啡因',24)+label(425,243,'腺苷',24)
        return 273,art,'两种分子都有含氮的双环骨架。右图用「核糖」简写与 9 位氮相连的糖基。'
    if key=='liver':
        art = shape('M54 161Q76 26 245 49L359 71Q476 61 500 95Q454 165 313 147Q196 202 74 207Z',RUST)
        art += stroke('M263 230V141L136 105M263 141L366 112',WATER,12)
        art += stroke('M306 230V148L417 122M306 148L343 130',GOLD,7)
        art += stroke('M258 14V80L169 69M258 80L335 96',GLASS,10)
        art += arrow('M263 220V174')+arrow('M306 220V174')+arrow('M258 71V31')
        art += label(150,30,'肝静脉')+stroke('M195 22H256',INK)
        art += label(192,248,'门静脉')+label(374,248,'肝动脉')
        return 277,art,'肝脏有两路血液供应。浅蓝为门静脉，金色为肝动脉，浅绿为肝静脉回流。'
    if key=='paths':
        art = label(121,39,'分子')+label(467,39,'脱去的位置')
        for index,site in enumerate([1,3,7]):
            left = 245+index*62
            art += label(left,39,f'N{site}')
            for row,missing in enumerate([0,3,1,7]):
                top = 76+row*54
                art += circle(left,top,23,WATER if missing==site else SAND)
                art += label(left,top+6,'H' if missing==site else 'CH₃',17)
        for row,name in enumerate(['咖啡因','副黄嘌呤','可可碱','茶碱']):
            art += label(118,84+row*54,name)+label(468,84+row*54,['—','3 位','1 位','7 位'][row],22,RUST)
        return 276,art,'后三行分别列出咖啡因脱去一个甲基后的产物。蓝色标出甲基被氢取代的位置。'
    if key=='kidney':
        return card([('血液中','咖啡因和代谢产物可以同时存在'),('肝脏中','副黄嘌呤等还会继续转化'),('尿液中','以代谢产物为主，原形占少数')],
                    '测定咖啡因浓度和测定全部代谢产物，回答的是不同问题。')
    return kinetics(key)


def daily(key):
    if key=='differences':
        return card([('清除速度','同一时间，体内还剩多少'),('敏感程度','同一浓度，身体反应有多强'),('耐受程度','同样的量，现在与过去有何不同')],
                    '一句「喝了没感觉」，分不清这三种情况。')
    if key=='gene':
        art = ''
        for index in range(45):
            left = 58+index*10
            art += stroke(f'M{left} {81-40*sin(index*.23)}V{81+40*sin(index*.23)}',SAND,5)
        for sign,tint in [(1,BLUE),(-1,RUST)]:
            art += line([(58+index*10,81+sign*40*sin(index*.23)) for index in range(45)],tint,4)
        art += label(280,180,'ADORA2A　编码腺苷 A₂A 受体')
        return 213,art,'基因名和受体名经常一起出现。图中未表示具体碱基序列。'
    if key=='night':
        art = ''
        for row,name in enumerate(['清醒','REM','N1','N2','N3']):
            art += label(52,44+row*45,name,20)+stroke(f'M93 {36+row*45}H530','#cbb595',1)
        path = 'M94 36'
        for offset,stage in [(12,2),(14,3),(18,4),(39,3),(20,1),(12,2),(10,3),(20,4),(27,3),(22,1),(25,0),(6,2),(11,3),(45,1),(30,2),(13,3),(38,1),(46,0)]:
            path += f'h{offset}V{36+stage*45}'
        art += stroke(path,BLUE,4)+label(125,260,'上床')+label(480,260,'起床')
        return 289,art,'睡眠分期示意。REM 为快速眼动睡眠，N3 为慢波睡眠。横轴不按比例。'
    if key=='trial':
        art = label(281,37,'追加剂量与距就寝的时间')
        for index,hours in enumerate([12,8,4]):
            left = 186+index*135
            art += label(left,85,f'{hours} 小时')
            for row,tint in enumerate([BLUE,RUST]):
                art += circle(left,126+row*57,17,tint)
        art += label(78,133,'100 毫克')+label(78,190,'400 毫克')
        art += box(60,224,440,46,PAPER)+label(280,255,'对照日：三粒均为安慰剂')
        return 291,art,'每个圆点代表一次试验。每个试验日早晨先服平日一天的量，图中只列追加量。'
    if key=='results':
        art = label(280,33,'与安慰剂相比，慢波睡眠减少的分钟数',22)
        for index,(hour,minutes) in enumerate([(12,20.6),(8,15.3),(4,29.7)]):
            top = 54+index*58
            art += label(82,top+29,f'睡前 {hour} 小时',20)+box(163,top,minutes*10,40,BLUE)
            art += label(501,top+29,str(minutes),23,RUST)
        return 238,art,'追加 400 毫克后，各时点的慢波睡眠平均减少量。这是试验剂量，不是饮用建议。'
    if key=='clock':
        art = stroke('M44 49V201H522',INK)+label(61,68,'褪黑素水平',18,INK,'start')
        art += stroke('M44 150H501',INK,1)+label(503,143,'阈值',17,INK)+label(493,230,'时间',18,INK)
        for delta,tint,name in [(0,BLUE,'安慰剂'),(85,RUST,'咖啡因')]:
            art += line([(55+index*4,182-126/(1+2**((215+delta-55-index*4)/19))) for index in range(115)],tint,4)
            art += stroke(f'M{185+delta} 150V210',tint)
            art += label(134+delta*3,33,name,22,tint)
        art += arrow('M185 226H270')+label(364,235,'约 40 分钟')
        return 265,art,'两条曲线越过同一阈值的时间相差约 40 分钟。曲线为示意，未绘出实测浓度。'
    if key=='heart':
        return card([('心悸','感到心跳明显、很重或不规则'),('心率','一分钟心跳多少次'),('血压','血液对血管壁施加的压力')],
                    '一项是感受，两项是可测的生理指标。')
    if key=='colon':
        art = stroke('M144 190V76Q144 41 179 58Q290 82 385 51Q417 51 417 84V180Q421 210 353 199Q291 189 291 247',INK,42)
        art += stroke('M144 190V76Q144 41 179 58Q290 82 385 51Q417 51 417 84V180Q421 210 353 199Q291 189 291 247',SAND,38)
        art += stroke('M417 174Q421 210 353 199Q291 189 291 247',ROSE,36)
        art += label(219,154,'乙状结肠')+stroke('M266 147L344 198',INK)
        art += label(181,248,'直肠')+stroke('M214 241H291',INK)
        return 280,art,'正面示意，粉色为测压关注的远端肠段。'
    if key=='balance':
        return gallery([('四杯咖啡',cup()),('等量的水',jar('water'))],
                       '两段试验各三天。每人一轮喝咖啡，另一轮喝等量的水。')
    if key=='cycling':
        art = circle(163,147,68,PAPER,INK)+circle(411,147,68,PAPER,INK)
        art += stroke('M163 147L227 68L275 147H163M225 68L375 54L275 147M411 147L358 22H387M227 68L206 30M181 30H232',BLUE,6)
        art += circle(275,147,23,SAND,INK)+stroke('M275 147L300 181H320',INK,5)+label(280,253,'固定赛程 · 比较完赛时间和平均功率')
        return 278,art,'计时赛限定路程。另一类实验则固定负荷，测能坚持多久。'
    if key=='weight':
        return card([('一段运动','脂肪为这段运动提供多少能量'),('一天','摄入多少能量，消耗多少能量'),('数月','体重、体脂是否持续改变')],
                    '短期的代谢变化，不能直接当作长期的减重结果。')
    if key=='withdraw':
        return card([('停后 12～24 小时','可能开始头痛、困倦'),('20～51 小时','症状往往较明显'),('2～9 天','症状可能持续的时间')],
                    '从停用时算起的常见时间范围。各行不能相加。')
    if key=='habit':
        art = ''
        for row,name in enumerate(['平时摄入','平时不摄入']):
            top = 67+row*101
            art += label(89,top,name)+label(89,top+29,'25 人',20,INK)
            for col,drinkname in enumerate(['咖啡因','安慰剂']):
                left = 260+col*171
                art += box(left-72,top-32,144,63,[SAND,GLASS][col])+label(left,top+8,drinkname)
        return 238,art,'两组每个人都试两种饮料，先后顺序在参加者之间平衡。'
    if key=='reduce':
        art = ''
        for index,name in enumerate(['普通豆','混合','低因豆']):
            center = 98+index*182
            for row in range(2):
                for col in range(3):
                    art += bean(center+44*(col-1),56+row*61,5 if row>=index else 1,.52,23)
            art += label(center,193,name)
        return 217,art,'图中用两种颜色区分普通豆和低因豆。实际挑选时，单看豆子的外观很难分辨。'
    if key=='limits':
        art = ''
        for index,(name,value) in enumerate([('健康成人 · 单次',200),('健康成人 · 全天分次',400),('孕期或哺乳期 · 全天',200)]):
            top = 28+index*68
            art += label(221,top+27,name,21,PINE,'end')+box(237,top,value*.49,39,[SAND,WATER,SAND][index])+label(489,top+27,f'{value} mg')
        return 239,art,'欧洲食品安全局的评估量。前两行不适用于孕期或哺乳期。单次摄入量计入全天总量。'
    if key=='people':
        return card([('妊娠与哺乳','看全天总量，包括咖啡以外的来源'),('儿童青少年','不套用成人参考量'),('用药期间','核对药品成分及相互作用')],
                    '同一杯量，对不同人群的意义可能不同。')
    if key=='label':
        return card([('每份','这一包或这一瓶有几份'),('每百毫升','实际喝下多少毫升'),('每公斤','实际喝下多少克饮料')],
                    '先对齐单位。1 克等于 1 000 毫克，1 千克等于 1 000 克。')
    raise KeyError(key)


def decaf(key):
    if key=='green':
        return gallery([('咖啡果',oval(0,0,40,52,'url(#skin)')),('生豆',bean(0,0,1,1,-21)),('熟豆',bean(0,0,5,1,27))],
                       '水洗处理在果实加工时进行。常见的脱因处理安排在生豆阶段。')
    if key=='diffuse':
        art = ''
        for index,name in enumerate(['清水','低咖啡因的提取液']):
            left = 16+267*index
            art += box(left,22,257,165,WATER)+bean(left+70,104,1,1.28,-12)
            for row in range(3):
                art += circle(left+60+row*6,69+row*34,8,RUST)
                art += circle(left+89,76+row*29,7,PINE)
                if index:
                    for col in range(3):
                        art += circle(left+157+col*32,48+row*48,7,PINE)
            art += arrow(f'M{left+82} 137h115')
            if not index:
                art += stroke(f'M{left+103} 75h94l-12 -8m12 8l-12 8',PINE,3)
            art += label(left+128,224,name)
        return 250,art,'红点为咖啡因，绿点代表其他可溶物。箭头表示主要的净迁移方向。'
    if key in ('swiss','extract'):
        water = key=='swiss'
        art = move(column(GLASS),121,147,1.12)+move(column(METAL),438,147,1.12)
        for left in (121,438):
            art += box(left-36,94,72,105,WATER)
            for row in range(3):
                for col in range(2):
                    xpos,ypos = left-14+col*28,115+row*32
                    if left==121:
                        art += bean(xpos,ypos,1,.29,32)
                    elif water:
                        art += circle(xpos,ypos,12,PINE)+circle(xpos+9,ypos-7,4,RUST)
                    else:
                        art += circle(xpos,ypos,7,RUST)
        if water:
            art += arrow('M122 69V42H438V68')+arrow('M438 225V254H122V226')
            art += label(280,29,'带出咖啡因的提取液',20)+label(280,287,'回流的生豆提取液',20)
            art += label(46,157,'豆槽',19)
            art += label(281,139,'活性炭吸附')+stroke('M344 132H399',INK)
            art += label(279,181,'红点 · 咖啡因',19,RUST)
        else:
            art += arrow('M121 69V42H280V254H438V226')
            art += label(153,29,'含咖啡因的 CO₂',20)+label(212,157,'萃取器',19)
            art += arrow('M438 69V42H535')+label(438,29,'CO₂ 回流',20)
            art += arrow('M23 254H121V226')+label(112,285,'回流的 CO₂',20)
            art += label(342,157,'吸收塔',19)
            art += stroke('M516 64H462V101l-7 -11m7 11l7 -11M462 193V239H516V254l-7 -11m7 11l7 -11',BLUE,3)+label(515,90,'水',20,BLUE)
            art += stroke('M462 111V183l-7 -11m7 11l7 -11',BLUE,3)
            art += arrow('M438 187V106')+arrow('M121 187V106')
            art += label(464,285,'含咖啡因的水',18,BLUE)
        return 309,art,('提取液循环，生豆留在左槽，活性炭留在右侧过滤器中。' if water else
                        '本例中，二氧化碳（棕箭头）在两只容器中都向上流。水（蓝箭头）从塔顶向下流，带走咖啡因（红点）。')
    if key=='phase':
        art = shape('M279 27H526V126H279Z',WATER,'none')
        art += stroke('M60 22V263H525',PINE,3)
        art += stroke('M64 243Q149 233 177 211Q227 193 279 126M177 211L207 23',BLUE,3)
        art += stroke('M60 126H279V263',INK,1)+circle(279,126,6,RUST)+circle(177,211,5,INK)
        art += label(35,43,'压')+label(35,71,'力')+label(128,116,'7.38 MPa',18,INK)+label(269,291,'31 ℃',19)
        art += label(137,161,'固态')+label(239,69,'液态')+label(407,79,'超临界区',23)+label(406,222,'气态')
        art += label(344,150,'临界点',21,RUST)+label(480,292,'温度 →',20)
        return 313,art,'二氧化碳相图局部，不按比例。右上方为超临界区，临界点在液气分界线末端。'
    if key=='solvent':
        art = ''
        for index,stages in enumerate([['湿生豆','溶剂萃取','脱除溶剂'],['水提取液','溶剂萃取','分离两相']]):
            top = 34+index*95
            for col,name in enumerate(stages):
                left = 22+185*col
                art += box(left,top,146,61,[SAND,GLASS][index])+label(left+73,top+38,name,21)
                if col:
                    art += arrow(f'M{left-34} {top+30}h31')
        return 219,art,'上排为直接法，下排为间接法的萃取段。看第一格，溶剂接触的对象不同。'
    if key=='decup':
        return gallery([('低因咖啡',cup()),('仍有少量咖啡因',label(0,9,'2～15 mg',29,RUST))],
                       '约 237 毫升一杯。范围来自美国 FDA 的消费资料。')
    raise KeyError(key)


def evidence(key):
    if key=='study':
        return card([('原始研究','随访一群人，记录饮用量和结局'),('荟萃分析','合并可比较的研究结果'),('伞状综述','汇集多项综述或荟萃分析')],
                    '同一批参加者可能出现在多篇分析中，人数不能逐篇相加。')
    if key=='filter':
        cone = shape('M-64 -45H64L11 37H-11Z',PAPER)+shape('M-49 -28H49L29 3H-29Z',COFFEE)
        return gallery([('未过滤',jar('coffee')),('纸滤',cone),('不喝咖啡',jar('water'))],
                       '三周共同准备期后随机分组，比较随后九周的血脂变化。')
    if key=='outcomes':
        return card([('2 型糖尿病','低因咖啡也观察到负相关'),('部分肝病','分清肝纤维化、肝硬化等结局'),('帕金森病','发病风险和患病后的进展不同')],
                    '这些研究观察的是饮用习惯与疾病的关系，不能据此判断咖啡能否治病。')
    if key=='design':
        art = ''
        for index,title in enumerate(['随机分配饮料','按既有习惯分组']):
            left = 20+270*index
            art += box(left,21,250,53,[GLASS,SAND][index])+label(left+125,55,title)
            art += arrow(f'M{left+125} 77v52')+box(left,136,250,55,PAPER)
            art += label(left+125,171,['观察当晚睡眠','随访多年后的结局'][index])
        return 219,art,'左边是睡眠试验，右边是队列研究。区别在于谁决定喝什么。'
    if key=='causes':
        art = label(280,46,'吸烟',24)+arrow('M242 51L146 111')+arrow('M319 51L414 111')
        art += box(27,120,202,56,SAND)+box(331,120,202,56,GLASS)
        art += label(128,156,'饮咖啡习惯')+label(432,156,'健康状况')
        art += arrow('M431 180V218H130V181')+label(278,256,'身体不适后改变饮用习惯',21,RUST)
        return 278,art,'上方示意潜在混杂路径，下方示意反向因果。图中不估计影响大小。'
    if key=='risk':
        art = label(280,36,'随访期间的全因死亡相对风险',22)
        art += stroke('M60 151H505M390 65V151',INK)
        for num in range(5):
            left = 60+110*num
            art += stroke(f'M{left} 152v6',INK)+label(left,185,f'{.7+num/10:.1f}',20)
        art += stroke('M159 97H258M159 88V106M258 88V106',BLUE,4)+circle(203,97,8,RUST)+label(203,74,'0.83',21)
        art += label(464,82,'参照组',20)+label(280,223,'95% 置信区间　0.79～0.88',21,BLUE)
        return 248,art,'以不喝咖啡的人为参照。圆点是每天喝三至四杯那组的合并风险估计值，横线表示置信区间。'
    if key=='journal':
        return card([('喝的时候','几点、哪一种、喝了多少'),('睡前','当天还喝过什么，有没有午睡'),('次日醒来','大概何时入睡，醒来感觉如何')],
                    '不必为了记录而增加摄入量，也不用半夜盯着钟看。')
    raise KeyError(key)


def render(number, draw):
    height, art, note = draw()
    name = f'caf{number}'
    marker = (f'<defs><marker id="{name}-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
              f'<path d="M0 0L6 3L0 6Z" fill="{RUST}"/></marker></defs>')
    return plate(name,number,height,marker+art,note,chapter=14)


CAFFEINE_PLATES = {'caf_map': roadmap, 'caf_opening': partial(render,1,opening)}
for group, names in [
    (drink,'structure plants pour sample serving other instant shenzhen'),
    (human,'body peak barrier process atp binding sites mouse release liver paths kidney half rates sum'),
    (daily,'differences gene night trial results clock heart colon balance cycling weight withdraw habit reduce limits people label'),
    (decaf,'green diffuse swiss phase extract solvent decup'),
    (evidence,'study filter outcomes design causes risk journal'),
]:
    for topic in names.split():
        CAFFEINE_PLATES['caf_'+topic] = partial(render,len(CAFFEINE_PLATES),partial(group,topic))
CAFFEINE_PLATES['caf_end'] = partial(render,len(CAFFEINE_PLATES),partial(opening,True))
