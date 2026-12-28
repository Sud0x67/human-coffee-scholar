from math import cos, sin, pi

from botanical import plate
from brewing import WATER, BLUE, COFFEE, INK, AMBER, shape, circle, vessel, arrow
from roasting import PINE, RUST, box, label, stroke


PAPER = '#fff9e8'
GLASS = '#d8e8de'
SAND = '#eacc9c'


def figure(number, height, content, caption):
    definitions = ('<defs><marker id="pour%d-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
                   '<path d="M0 0L6 3L0 6Z" fill="#994b29"/></marker></defs>' % number)
    return plate(f'pour{number}', number, height, definitions + content, caption, chapter=9)


def oval(left, top, width, height, colour, edge=INK):
    return f'<ellipse cx="{left}" cy="{top}" rx="{width}" ry="{height}" fill="{colour}" stroke="{edge}" stroke-width="2"/>'


def move(art, left, top, scale=1):
    return f'<g transform="translate({left} {top}) scale({scale})">{art}</g>'


def roadmap():
    parts = [('一　认识手冲咖啡', ['什么是手冲咖啡', '手冲器具', '滤杯图鉴']),
             ('二　从第一滴水到一杯咖啡', ['水柱、流量与落点', '闷蒸与排气', '第一杯手冲咖啡', '不同的注水方法']),
             ('三　调整与复现', ['粉床与水流', '手冲的重复性', '如何调整下一杯', '改变配方与杯量'])]
    top = 8
    count = 0
    art = ''
    for index, (title, topics) in enumerate(parts):
        art += label(280, top+33, title, 25)
        bottom = top+72+60*(len(topics)-1)
        art += stroke(f'M68 {top+72}V{bottom}', INK, 3)
        for offset, topic in enumerate(topics):
            count += 1
            row = top+72+60*offset
            art += circle(68, row, 8, RUST) + stroke(f'M76 {row}H110', INK)
            art += (f'<a href="#chapter9-{count}" aria-label="9.{count} {topic}">'
                    + box(110, row-25, 411, 51, [PAPER, '#deebe3', '#f7e4c7'][index])
                    + label(161, row+8, f'9.{count}', 23, RUST)
                    + label(215, row+8, topic, 23, PINE, 'start') + '</a>')
        top = bottom+42
    return ('<figure id="pour-map"><svg role="group" aria-label="第九章阅读导图" viewBox="0 0 560 842">'
            '<rect width="560" height="842" fill="#f6efdd"/>' + art
            + '</svg><figcaption>第九章阅读导图　选滤杯，练注水，再用第二杯检验第一杯的判断。</figcaption></figure>')


def cone(level=0, bed='M-58.7 44H58.7L0 132Z', wet=True):
    art = shape('M-93 4L-13 122H13L93 4Z', GLASS, PINE)
    art += shape('M-88 0L0 132L88 0Z', PAPER)
    if level:
        extent = 88-level*2/3
        art += shape(f'M-{extent} {level}H{extent}L0 132Z', WATER, 'none')
    if bed:
        art += shape(bed, COFFEE if wet else AMBER) + shape(bed, 'url(#grain)')
    art += stroke('M-75 123H-12M12 123H75', PINE, 5)
    return art


def kettle():
    return (stroke('M42 40C107 -12 98 112 54 87', PINE, 10)
            + shape('M-54 77C-119 70 -72 4 -140 6L-140 14C-88 16 -120 95 -51 99Z', GLASS)
            + shape('M-41 26H41L65 97Q67 113 47 113H-47Q-67 113 -65 97Z', 'url(#green)')
            + oval(0,26,42,7,SAND) + oval(0,15,12,9,COFFEE)
            + stroke('M-28 44L-41 89', PAPER, 5))


def path():
    art = move(cone(21), 191, 23, .97) + move(vessel(0,0,'#955028',58),191,279,.91)
    art += stroke('M191 6V54', BLUE, 5) + stroke('M191 155V229', COFFEE, 3)
    for start, end, title in [(211,56,'热水'),(219,86,'咖啡粉'),(214,116,'滤纸'),(191,176,'滴下的咖啡液'),(239,254,'分享壶')]:
        art += stroke(f'M{start} {end}H329', INK, 1.5) + label(350,end+7,title,22,PINE,'start')
    return figure(1,302,art,'手冲的水路。水穿过粉层和滤纸，咖啡液从底孔滴进壶里。')


def setup():
    art = move(kettle(),167,43,1.05) + move(cone(bed=None),375,33,.83)
    art += move(vessel(0,0,GLASS,0),126,306,.87) + box(266,227,228,69,'#95ac99')
    art += box(330,246,101,33) + label(380,270,'0.0 g',22) + circle(461,262,10,RUST)
    art += stroke('M267 217H493', PINE, 8)
    for left, top, title in [(131,192,'手冲壶'),(386,192,'滤杯与滤纸'),(126,342,'耐热接杯'),(381,342,'电子秤')]:
        art += label(left,top,title,22)
    return figure(2,364,art,'一人份的基本器具。另备计时器，或用带计时功能的电子秤。')


def scale():
    art = ''
    for left, title in [(146,'累计注水量'),(414,'滴入壶中的液重')]:
        art += move(cone(24),left,16,.72) + move(vessel(0,0,COFFEE,52),left,210,.87)
        art += box(left-78,212,156,30,'#8ba593') + box(left-34,219,68,16)
        art += stroke(f'M{left} 111v22', COFFEE, 2)
        art += label(left,278,title,22)
    art += stroke('M82 108H136M156 108H210M82 108V210M210 108V210',PINE,4)
    art += stroke('M355 105H400M428 105H520V251H496',RUST,6)
    art += stroke('M24 252H536',INK)
    return figure(3,301,art,'左边的支座也在秤上；右边的棕色支架落在桌上。两边都在注水前归零。')


def beds():
    art = move(cone(wet=False),145,45,1.16)
    art += shape('M298 48L339 203H481L522 48Z',GLASS)
    art += shape('M310 44L347 194H473L510 44Z',PAPER)
    bed = 'M333 138H487L473 194H347Z'
    art += shape(bed,AMBER) + shape(bed,'url(#grain)')
    art += label(145,244,'锥形纸') + label(410,244,'平底纸')
    return figure(4,272,art,'过中心的剖面。粉面都已摇平，棕色部分表示粉层，白色为滤纸。')


def flutes(left, top, count, inner, outer, colour):
    points = []
    for index in range(count*2):
        angle = index*pi/count
        radius = inner if index%2 else outer
        points.append(f'{left+radius*cos(angle):.1f} {top+radius*sin(angle):.1f}')
    return shape('M'+'L'.join(points)+'Z',colour)


def filter_guide(model):
    art = oval(149,243,118,10,'#ddcfac','none')
    if model in ('v60','switch'):
        if model == 'v60':
            art += stroke('M232 72C313 29 289 167 190 151',PINE,12)
            art += oval(143,225,112,14,'#97b2a0')
        else:
            art += shape('M70 182H216L236 240H50Z','#365449')
            art += stroke('M145 211L270 175', INK, 10)
        art += shape('M31 52Q140 67 255 52L159 218H127Z',GLASS)
        for index in range(8):
            start = 39+index*27
            art += stroke(f'M{start} 58Q{101+index*14} 134 {128+index*4} 207','#719988',3)
        art += oval(143,52,112,24,'#aac8bb',PINE)
        art += oval(143,53,104,20,GLASS,'#93a995')
        for index in range(7):
            start = 56+index*24
            art += stroke(f'M{start} 53q9 -12 23 -13','#719988',1.6)
        art += oval(143,52,112,24,'none',PINE)
    if model == 'v60':
        art += circle(414,131,99,GLASS,PINE)
        for index in range(12):
            art += f'<g transform="rotate({index*30} 414 131)">' + stroke('M414 35Q473 86 437 128',PINE,3) + '</g>'
        art += circle(414,131,23,COFFEE)
    elif model == 'switch':
        for top, lift in [(35,0),(149,26)]:
            art += shape(f'M326 {top}h163v61H326Z',WATER,'none')
            art += stroke(f'M326 {top+61}h62v19M427 {top+80}v-19h62',PINE,6)
            art += circle(408,top+42-lift,27,'#91a5a5',PINE) + circle(400,top+32-lift,6,PAPER)
            art += label(521,top+52,'开' if lift else '关',21)
        art += arrow('M408 198V250')
    elif model == 'wave':
        art += stroke('M217 98C305 61 296 196 200 185',PINE,12)
        art += oval(145,226,111,14,PINE)
        art += shape('M37 75L86 220H204L253 75Z',GLASS)
        for index in range(14):
            start = 34+index*16.5
            bottom = 88+index*9
            art += shape(f'M{start} 52l10 -10L{bottom+4} 201H{bottom}Z',PAPER)
        art += oval(149,50,114,23,PAPER)
        art += '<g transform="translate(149 50) scale(1 .2)">' + flutes(0,0,20,91,110,'#e3c8a0') + '</g>'
        art += oval(149,50,83,15,PAPER,'#ccae84')
        art += stroke('M38 77Q147 121 252 77',PINE,3)
        art += circle(412,134,97,GLASS,PINE) + circle(412,134,64,'#adcdc4',PINE)
        for left, top in [(412,98),(381,152),(443,152)]:
            art += circle(left,top,10,COFFEE)
    elif model == 'melitta':
        art += stroke('M224 98C303 48 300 192 205 172',RUST,13)
        art += oval(146,224,113,16,RUST)
        art += shape('M29 49L94 207H196L261 49Z',PAPER)
        art += oval(145,49,116,25,PAPER)
        art += shape('M27 83Q145 128 263 83L200 219H90Z','url(#pulp)')
        art += shape('M306 64Q415 4 524 64L465 213H365Z',PAPER)
        art += stroke('M306 64L365 213H465',AMBER,6)
    elif model == 'chemex':
        art += shape('M37 18H252L174 117L239 219Q249 246 214 246H74Q40 246 51 219L115 117Z',GLASS)
        art += shape('M61 211H230L239 226Q241 239 216 239H74Q49 239 53 226Z',COFFEE)
        art += shape('M40 19H236L145 122Z',PAPER)
        art += stroke('M248 20L168 117L199 169',BLUE,4)
        art += shape('M91 91Q145 100 196 91L181 117L196 145Q145 154 91 145L108 117Z','url(#shell)')
        art += stroke('M104 117Q146 130 185 117L214 148',COFFEE,4)
        art += shape('M310 34L391 147V228H433V147L514 34',GLASS,'none')
        art += stroke('M310 34L391 147V228M433 228V147L514 34',PINE,4)
        art += stroke('M319 32L401 155L473 32',AMBER,2)
        art += stroke('M406 155L478 32M411 155L483 32',AMBER,2)
        art += arrow('M422 217V156L505 35')
    elif model == 'origami':
        for index in range(10):
            left = 25+index*24
            bottom = 115+index*6
            art += shape(f'M{left} 51L{left+12} 83L{bottom+3} 207L{bottom} 202Z','#aa603f')
            art += shape(f'M{left+12} 83L{left+24} 51L{bottom+6} 202L{bottom+3} 207Z','#ebad72')
        art += oval(145,174,104,10,'none',INK)
        art += stroke('M41 174Q145 199 249 174',INK,9)
        art += flutes(417,132,20,78,110,'#d98751') + circle(417,132,77,PAPER)
        art += stroke('M417 132L478 85',INK,1.8) + circle(417,132,3,INK)
    guides = {
        'v60':(5,'锥角 60°','俯视 · 螺旋肋与大孔','V60 的侧面和俯视示意。肋骨只画出走向，省略短肋。'),
        'wave':(6,'平底波浪纸','俯视 · 三孔','Wave 185。左为装纸后的侧视示意，右为取出滤纸后看到的杯底。'),
        'melitta':(7,'梯形宽面','扇形纸 · 两道压缝','Melitta Aroma Filter。右图棕线标出滤纸的侧缝与底缝。'),
        'chemex':(8,'玻璃壶与木环','三层纸侧 · 空气上行','CHEMEX 颈部剖面。右侧三条细线代表三层纸，箭头为排气方向。'),
        'origami':(9,'折棱与托架','俯视 · 锥形纸','ORIGAMI S。俯视图中，棕线表示纸缝。二十道折棱与纸壁之间留有空隙。'),
        'switch':(10,'玻璃锥与开关','钢球与出口','SWITCH 的球阀剖面。上图钢球封住出口，下图钢球抬起。省略连杆。')}
    number, title, feature, caption = guides[model]
    art += label(145,291,title,22) + label(415,291,feature,21)
    return figure(number,315,art,caption)


def flow():
    art = label(280,35,'空杯练习 · 累计注水量（克）',23)
    for index, values in enumerate([(25,50,75,100),(15,30,65,100)]):
        top = 97+index*89
        art += label(75,top+26,['匀速','先慢后快'][index],20)
        for offset, value in enumerate(values):
            left = 147+offset*100
            if not index:
                art += label(left+43,77,f'{(offset+1)*5} 秒',20)
            art += box(left,top,86,44) + label(left+43,top+30,value,23)
            art += stroke(f'M{left} {top+53}h{value*.85}',BLUE,6)
    return figure(11,262,art,'两次都在 20 秒内倒完 100 克水。绿线长度表示截至这一刻已注入的水量。')


def jet():
    art = ''
    for index, title in enumerate(['低处连续','高处连续','水柱断开']):
        left = 98+index*182
        start = 109 if not index else 33
        end = 137 if index==2 else 212
        art += shape(f'M{left-63} {start-27}h72v27h-18v-10h-54Z',GLASS)
        art += shape(f'M{left-7} {start}Q{left-4} {start+39} {left-3} {end}h6Q{left+4} {start+39} {left+7} {start}Z',BLUE,'none')
        if index==2:
            for top in [146,163,183,205]:
                art += oval(left,top,4,6,BLUE,BLUE)
        art += box(left-75,212,150,32,WATER) + label(left,281,title,22)
    return figure(12,307,art,'从壶嘴到水面的落差。断开的位置随流量和壶嘴形状而变，图中没有规定高度。')


def mix():
    art = shape('M35 62H525L318 246H242Z',WATER)
    bed = 'M101 121Q173 115 203 145Q281 235 357 145Q390 116 459 121L318 246H242Z'
    art += shape(bed,SAND) + shape(bed,'url(#grain)')
    art += stroke('M280 8V163', BLUE, 9)
    art += arrow('M147 109Q197 108 243 170') + arrow('M413 109Q363 108 317 170')
    for left, top in [(253,143),(306,132),(267,113),(294,154),(302,97)]:
        art += circle(left,top,5,AMBER,INK)
    for offset in range(7):
        for sign in [-1,1]:
            art += circle(280+sign*(43+offset*12),184-offset*9,6,AMBER,INK)
    art += label(127,40,'颗粒下滑') + label(440,40,'颗粒下滑')
    art += shape('M242 246H318V266H242Z', PINE)
    art += stroke('M318 257H382', INK, 1.5) + label(450,264,'封住出口',20)
    return figure(13,286,art,'透明颗粒实验的局部剖面，横向放大。箭头表示周围颗粒滑入凹处的方向。')


def tracks():
    art = ''
    for index, title in enumerate(['定点','小圈','由内向外']):
        left = 99+index*181
        art += circle(left,111,85,PAPER,INK) + circle(left,111,72,SAND) + circle(left,111,72,'url(#grain)')
        if index==1:
            art += arrow(f'M{left} 78a33 33 0 1 1 -22 8')
        if index==2:
            points = []
            for step in range(105):
                radius = step*.57
                points.append(f'{left+radius*cos(step*.15):.1f} {111+radius*sin(step*.15):.1f}')
            art += arrow('M'+'L'.join(points))
        art += circle(left,78 if index==1 else 111,6,BLUE)
        art += label(left,236,title,22)
    return figure(14,261,art,'俯视粉面。绿点是起点，箭头表示落点的移动方向。白圈是露出的滤纸。')


def bloom():
    art = ''
    for index, title in enumerate(['初湿','气泡浮出','粉层回落']):
        left = 99+181*index
        peak = [109,8,80][index]
        bed = f'M{left-73} 109Q{left} {peak} {left+73} 109V183H{left-73}Z'
        art += box(left-76,41,152,146,WATER)
        art += shape(bed,AMBER if not index else COFFEE) + shape(bed,'url(#grain)')
        for offset in range([4,13,2][index]):
            art += circle(left-53+(offset*41)%112,51+(offset*27)%92,4+offset%6,PAPER,INK)
        art += label(left,231,title,22)
    return figure(15,255,art,'闷蒸时粉层局部的变化。气泡既有从颗粒中逸出的气体，也有原来困在粉粒间的空气。')


def rows(number, heading, data, widths, caption, height=51):
    art = label(280,38,heading,24)
    for index, row in enumerate(data):
        top = 60+height*index
        art += box(12,top,536,height-3,[GLASS,PAPER,'#f5e4c8'][0 if index==0 else index%2+1])
        start = 12
        for value, width in zip(row,widths,strict=True):
            art += label(start+width/2,top+height/2+6,value,20 if len(str(value))>7 else 21,RUST if index and start==12 else PINE)
            start += width
    return figure(number,top+height+14,art,caption)


def card():
    return rows(16,'V60 02　15 克粉 · 240 克水 · 92 ℃',[
        ('计时','动作','本段','秤上累计'),
        ('0:00—0:10','润湿','45 克','45 克'),
        ('0:10—0:40','等待','—','45 克'),
        ('0:40—1:00','绕圈','95 克','140 克'),
        ('1:00—1:20','等待','—','140 克'),
        ('1:20—1:40','注水','100 克','240 克'),
        ('1:40 以后','排水','—','240 克')],[175,101,120,140],
        '一人份练习卡。时间为分:秒，粉水比 1∶16。收壶以后等水面退到粉层再移杯。',46)


def steps():
    art = ''
    for index, (time, title, level) in enumerate([('0:10','注到 45 克',0),('0:40','闷蒸结束',0),('1:00','到 140 克',15),
                                                   ('1:20','停顿结束',38),('1:40','到 240 克',10),('移杯','露出粉面',0)]):
        left, top = 98+182*(index%3), 12+170*(index//3)
        art += move(cone(level),left,top+28,.64)
        if index in (0,2,4):
            art += stroke(f'M{left} {top}v57',BLUE,4)
        if index==1:
            for offset in range(5):
                art += circle(left+offset*10-20,top+52+offset%2*5,4,PAPER,INK)
        art += label(left,top+150,time+'  '+title,20)
    return figure(17,356,art,'从第一滴水碰到粉时计时。各图标的是这一步结束的时刻，水量为累计值。蓝色水位只作示意。')


def pulse():
    art = ''
    for index, title in enumerate(['连续注水','分段注水']):
        top = 85+index*108
        art += label(82,top+8,title,21)
        art += stroke(f'M151 {top}H521',INK)
        for start, end in ([(0,10),(40,79)] if not index else [(0,10),(40,60),(80,100)]):
            left = 151+start*3.7
            art += box(left,top-14,(end-start)*3.7,28,BLUE)
            art += label(left,top-25,f'{start}秒',18)
            art += label(151+end*3.7,top+45,f'{end}秒',18)
    return figure(18,265,art,'同样用粉 15 克、水 240 克。深青色为注水时段，空白为停顿。两行分别在 79 秒和 100 秒收壶。')


def kasuya():
    return rows(19,'4∶6 法　20 克粉 · 300 克水',[
        ('开始','本次注水','累计','分组'),('0:00','60 克','60 克','前 40%'),
        ('0:45','60 克','120 克','前 40%'),('1:30','60 克','180 克','后 60%'),
        ('2:10','60 克','240 克','后 60%'),('2:40','60 克','300 克','后 60%')],
        [108,142,143,143],'粕谷哲公布的示例，3:30 移杯。左列是各次开始注水的时刻，累计量指该次注完后的读数。',48)


def split():
    art = label(280,42,'前 120 克水',24)
    for index, first in enumerate([50,70]):
        top = 72+index*85
        art += label(52,top+36,'甲乙'[index],23)
        for start, end, colour in [(0,first,SAND),(first,120,WATER)]:
            art += box(89+start*3.6,top,(end-start)*3.6,56,colour)
            art += label(89+(start+end)*1.8,top+36,f'第{"二" if start else "一"}注 {end-start} 克',21)
    return figure(20,244,art,'对照练习。甲乙两杯各用粉 20 克。头两次注水后，各再注三次，每次 60 克。')


def hoffmann():
    return rows(21,'单杯 V60　15 克粉 · 250 克水',[
        ('注水时刻','秤上累计','注水后'),('0:00—0:10','50 克','轻摇、等排气'),
        ('0:45—1:00','100 克','停 10 秒'),('1:10—1:20','150 克','停 10 秒'),
        ('1:30—1:40','200 克','停 10 秒'),('1:50—2:00','250 克','轻摇、等滤完')],
        [193,145,198],'霍夫曼单杯法。首尾两注后各轻摇约 5 秒。',48)


def steep():
    art = ''
    for index, title in enumerate(['关阀浸泡','2:00 开阀']):
        left = 145+270*index
        art += move(cone(10+index*21),left,26)
        art += shape(f'M{left-29} 151h58v56h-58Z',WATER,'none')
        art += stroke(f'M{left-29} 151v56h19m20 0h19v-56',PINE,5)
        art += circle(left,195-18*index,14,'#819a98',PINE)
        if index:
            art += arrow(f'M{left} 194v48')
        art += label(left,271,title,22)
    return figure(22,298,art,'本书浸泡练习。关阀注水，计时从第一滴水落到粉上算起。阀体作剖面示意，省略拨杆。')


def surface():
    art = ''
    for index, (title, bed) in enumerate([('中央凹陷','M-58.7 44Q0 111 58.7 44L0 132Z'),
                                          ('表面平整','M-58.7 44H58.7L0 132Z'),
                                          ('杯壁挂粉','M-83 8L-53 55H53L83 8L0 132Z')]):
        left = 99+index*181
        art += move(cone(bed=bed),left,34,.91) + label(left,200,title,21)
        if index == 2:
            for offset in range(11):
                for side in [-1,1]:
                    art += circle(left+side*(68-offset*2.5),48+offset*3.3,2+offset%2,COFFEE)
    return figure(23,228,art,'三种湿粉床的剖面。表面能看到粉粒最后停在哪里，看不出各处流过多少水。')


def slow():
    art = move(cone(38),144,31,1.1) + move(cone(8),410,31,1.1)
    for index in range(9):
        art += circle(391+index*4.6,145+20*sin(index*pi/8),3,SAND)
    for left in [144,410]:
        art += oval(left,201,4,7,COFFEE)
    art += label(144,252,'浅水 · 接近滤完') + label(410,252,'深水 · 检查阻力')
    return figure(24,281,art,'同样滴得慢，先看粉层上方还剩多少水。右图浅色小点示意聚集的细粉，只是可能的原因之一。')


BREWS = [(145,184,322.3,1.42),(143,189,325.6,1.41),(143,185,325.5,1.42),
         (139,190,325.9,1.43),(133,188,325.5,1.43)]


def clock(seconds):
    return f'{seconds//60}:{seconds%60:02d}'


def repeat():
    art = label(280,38,'从 2:00 看最后一段',23)
    for index, (stop, end, _, _) in enumerate(BREWS):
        top = 85+index*53
        left = 78+(stop-120)*5.2
        right = 78+(end-120)*5.2
        art += label(40,top+7,str(index+1),21)
        art += stroke(f'M78 {top}H{left}',BLUE,13) + stroke(f'M{left} {top}H{right}',AMBER,13)
        art += label(left,top-14,clock(stop),19,BLUE) + label(right,top-14,clock(end),19,RUST)
        art += label(503,top+7,f'{end-stop} 秒',20)
    art += label(158,348,'深青 · 仍在注水',20,BLUE) + label(410,348,'棕色 · 停水后排水',20,RUST)
    return figure(25,370,art,'Gagné 的五次手冲。每行从 2:00 起算，右侧秒数是停止注水到水面退至粉层的间隔。')


def results():
    data = [('壶次','闷蒸用水','成品液重','浓度')]
    for index, ((_, _, mass, tds), water) in enumerate(zip(BREWS,[77,75,76,77,77],strict=True)):
        data.append((str(index+1),f'{water} 克',f'{mass} 克',f'{tds}%'))
    return rows(26,'五壶 V60 的称量与测量',data,[92,142,170,132],'同一组冲煮记录。浓度为整壶咖啡液的 TDS，成品液重不含留在湿粉中的液体。',47)


def dilute():
    art = move(vessel(0,0,COFFEE,80,1.24),140,185) + move(vessel(0,0,'#865333',88,1.24),410,185)
    art += label(410,32,'加 5 克温水',22,BLUE) + arrow('M410 42V92')
    art += label(140,233,'原液 50 克',22) + label(410,233,'兑水后 55 克',22)
    return figure(27,263,art,'兑水后，浓度约为原来的 91%（50 ÷ 55）。颜色仅作区分。')


def diagnose():
    return rows(28,'对照练习 · 每次只选一行',[
        ('观察到的现象','下一杯试试','比较'),
        ('快而淡','稍微磨细','浓淡'),
        ('积水、发干','稍微磨粗','干涩感'),
        ('中央有深坑','移动落点','坑深与滋味'),
        ('边缘有干粉','扩大第一圈','湿润范围'),
        ('摇晃后流得慢','少摇一次','排水时间'),
        ('换水后偏酸','换回原水','酸感')],
        [198,174,164],'同一种现象可能有几种成因。每次只改一项，便于比较前后两杯。',43)


def resize():
    return rows(29,'用水量和杯中液重分开记',[
        ('粉量','注水量','成品液重'),
        ('15 克','240 克','示例 210 克'),
        ('18 克','288 克','目标 250 克'),
        ('30 克','480 克','另称实重')],
        [142,168,226],'三份配方的粉水比都是 1∶16。右栏是换算练习，不是实测报告。')


def bypass():
    art = label(280,39,'前两段都注到 140 克',23)
    for index, title in enumerate(['再浇 55 克','再浇 115 克']):
        left = 140+index*280
        art += label(left,86,title,22)
        art += move(cone(17),left,118,.72) + move(vessel(0,0,COFFEE,65),left,322,.83)
        art += arrow(f'M{left} 96v43')
        art += stroke(f'M{left} 215v54',COFFEE,3)
    art += label(258,229,'60 克',20,BLUE) + label(258,256,'另加',20,BLUE)
    art += arrow('M228 219H176V251')
    art += label(140,359,'移杯后兑水',21) + label(420,359,'全部浇在粉上',21)
    return figure(30,380,art,'两条水路。左边的 60 克清水等移走滤杯后再加，右边不另加水。')


def record():
    art = label(30,40,'日期',20,PINE,'start') + stroke('M82 43H194',INK,1)
    art += label(217,40,'豆子与烘焙日',20,PINE,'start') + stroke('M348 43H530',INK,1)
    lines = ['滤杯与滤纸','水源与壶温','磨豆机与刻度','粉重与注水量','各段时间与累计量','收壶／移杯时刻','成品液重','喝到的差别','下次想改的地方']
    for index, title in enumerate(lines):
        top = 82+index*38
        art += label(30,top,title,20,PINE,'start') + stroke(f'M218 {top+3}H530','#baa383',1)
    return figure(31,415,art,'每壶记一张。比较两杯时，给各自的记录标上杯号。')


POUR_PLATES = {
    'pour_map': roadmap,
    'pour_path': path,
    'pour_setup': setup,
    'pour_scale': scale,
    'pour_beds': beds,
    'pour_v60': lambda: filter_guide('v60'),
    'pour_wave': lambda: filter_guide('wave'),
    'pour_melitta': lambda: filter_guide('melitta'),
    'pour_chemex': lambda: filter_guide('chemex'),
    'pour_origami': lambda: filter_guide('origami'),
    'pour_switch': lambda: filter_guide('switch'),
    'pour_flow': flow,
    'pour_jet': jet,
    'pour_mix': mix,
    'pour_tracks': tracks,
    'pour_bloom': bloom,
    'pour_card': card,
    'pour_steps': steps,
    'pour_pulse': pulse,
    'pour_kasuya': kasuya,
    'pour_split': split,
    'pour_hoffmann': hoffmann,
    'pour_steep': steep,
    'pour_surface': surface,
    'pour_slow': slow,
    'pour_repeat': repeat,
    'pour_results': results,
    'pour_dilute': dilute,
    'pour_diagnose': diagnose,
    'pour_resize': resize,
    'pour_bypass': bypass,
    'pour_record': record,
}
