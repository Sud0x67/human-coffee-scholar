from functools import partial
from math import cos, sin, pi

from botanical import plate
from brewing import AMBER, BLUE, COFFEE, INK, WATER, arrow, circle, grit, shape, vessel
from pourover import GLASS, PAPER, SAND, move, oval
from roasting import PINE, RUST, box, label, stroke


LEAF = '#728947'
GOLD = '#e39d38'
RED = '#b64332'
ROSE = '#d68370'
SKIN = '#eac399'
STEEL = '#aac2b8'
PARTS = [
    ('一　人是如何感知咖啡的', ['嗅觉与味觉', '鼻前嗅觉与鼻后嗅觉', '酸、甜、苦、咸与鲜', '口感、醇厚度与余味', '为什么每个人喝到的咖啡不同']),
    ('二　咖啡的风味', ['咖啡里的花香与水果香', '咖啡风味轮与感官词典', '咖啡风味图鉴', '风味描述的主观性与局限']),
    ('三　咖啡杯测与评价', ['什么是杯测', '杯测的器具与流程', '咖啡的温度与风味变化', '从百分制到咖啡价值评估体系', '高分咖啡一定更好喝吗']),
    ('四　建立自己的品鉴能力', ['感官训练与盲测', '家庭杯测练习', '个人品鉴记录']),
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
            art += (f'<a href="#chapter12-{count}" aria-label="12.{count} {topic}">'
                    + box(73,top,455,41,[PAPER,GLASS,'#f4dfc1','#e7ebcf'][index])
                    + label(124,top+28,f'12.{count}',21,RUST)
                    + label(177,top+28,topic,22,PINE,'start') + '</a>')
            top += 46
        top += 5
    return ('<figure id="sensory-map"><svg role="group" aria-label="第十二章阅读导图" viewBox="0 0 560 976">'
            '<rect width="560" height="976" fill="#f6efdd"/>' + art +
            '</svg><figcaption>第十二章阅读导图　从剥一只橘子到独立完成一次杯测。</figcaption></figure>')




def turn(art, angle):
    return f'<g transform="rotate({angle})">{art}</g>'


def leaf(colour=LEAF):
    return (shape('M0 0Q-18 -40 25 -81Q44 -32 0 0Z',colour,PINE)
            + stroke('M0 0L23 -76M6 -21L21 -31M11 -37L5 -53',PINE,1.5))


def citrus(lemon=False):
    rind = '#eac347' if lemon else '#d6731e'
    art = circle(0,0,74,rind,INK)+circle(0,0,66,PAPER)
    for index in range(10):
        art += turn(shape('M0 -5L-18 -59Q0 -66 18 -59Z','#f3d36f' if lemon else '#ed9f36',PAPER)
                    + stroke('M0 -12L-8 -50M4 -31L10 -54',SAND,1.5),index*36)
    return art+circle(0,0,6,PAPER)


def flower(pink=False):
    art = turn(leaf(),-68)+turn(leaf(),85)
    for layer in range(3 if pink else 1):
        for index in range(7):
            petal = oval(0,-32,22,36,[ROSE,RED,'#ae473b'][layer] if pink else PAPER)
            art += turn(move(petal+stroke('M0 -15V-44',SAND,1),0,0,1-layer*.25),index*360/7+layer*19)
    return art+circle(0,0,12,GOLD,INK)


def strawberry():
    art = shape('M-54 -20C-67 -78 72 -82 54 -16Q39 62 0 73Q-37 64 -54 -20Z',RED)
    for row in range(5):
        for column in range(6-row):
            art += oval((column-(5-row)/2)*16,row*20-32,2,4,SAND,GOLD)
    return art+shape('M0 -48L-42 -31L-27 -52L-56 -55L-4 -65L3 -89L9 -64L51 -53L27 -51L40 -27L6 -46L0 -24Z',LEAF,PINE)


def apple():
    return (shape('M0 -51C-105 -93 -66 89 -6 64C61 90 106 -86 0 -51Z','#cf6240')
            + stroke('M-40 -29Q-51 -12 -39 19',SAND,6)+stroke('M0 -47L9 -85',INK,5)
            + move(turn(leaf(),62),3,-66,.72))


def cut_apple():
    return (apple()+shape('M0 -43C-94 -84 -52 79 -5 56C56 82 97 -80 0 -43Z',PAPER)
            + stroke('M0 -38V49',SAND,3)+oval(-10,6,4,8,COFFEE)+oval(10,6,4,8,COFFEE))


def grapes(dry):
    art = stroke('M-50 -48Q0 -30 23 -80',PINE,4)+move(turn(leaf(),63),12,-61,.8) if not dry else ''
    for row in range(4 if not dry else 3):
        for column in range(4-row):
            left = (column-(3-row)/2)*38
            top = -36+row*32
            if dry:
                piece = shape('M-17 -4Q-18 -18 -5 -12Q21 -18 17 6Q9 16 -12 10Z',COFFEE)
                piece += stroke('M-12 -4q7 9 13 4t11 6M-6 -7l14 3',AMBER)
                art += move(turn(piece,(row*53+column*17)%93-42),left,top)
            else:
                art += circle(left,top,22,'#75556b',COFFEE)+circle(left-7,top-8,5,'#b3959c')
    return art


def nut(round_nut):
    unit = shape('M0 -39C48 -19 46 32 0 39C-46 31 -48 -14 0 -39Z' if round_nut else
                 'M0 -54C31 -17 35 43 0 46C-37 41 -31 -26 0 -54Z',AMBER)
    for left in [-15,-6,5,14]:
        unit += stroke(f'M{left/2} -24q{left} 22 0 47',COFFEE,1.5)
    if round_nut:
        unit += oval(0,25,25,11,SAND)
    return move(turn(unit,-25),-32,17)+move(turn(unit,36),30,-17)


def caramel():
    piece = shape('M-28 -18L8 -33L32 -14L22 22L-7 28L-30 8Z',AMBER)
    piece += shape('M-28 -18L8 -33L32 -14L0 2Z',GOLD)+stroke('M0 2L-7 28',RUST)
    return move(piece,-39,15)+move(turn(piece,30),14,-34)+move(turn(piece,12),36,26)


def tile(colour):
    art = shape('M-52 -61H52V69H-52Z',COFFEE)
    for left in (-47,2):
        for top in (-57,-16,25):
            art += box(left,top,45,37,colour)+stroke(f'M{left+5} {top+27}v-22h32',AMBER,2)
    return turn(art,16)


def dish(colour, powder=False):
    art = oval(0,6,84,61,PAPER)+oval(0,4,70,49,colour)
    if colour==PAPER:
        for index in range(100):
            angle = index*2.4
            radius = (index+1)**.5*5.6
            art += move(turn(oval(0,0,5,2,PAPER,SAND),index*29),radius*cos(angle),radius*sin(angle)*.65)
    elif powder:
        art += grit(-48,-24,96,56,7)
    else:
        art += stroke('M-49 -6Q-33 -35 6 -28',PAPER,4)
    return art


def spice(clove):
    if clove:
        unit = shape('M-9 -12L-4 48H4L10 -12L19 -26L0 -20L-18 -26Z',COFFEE)+circle(0,-30,12,AMBER,COFFEE)
        return move(turn(unit,-34),-41,9)+move(turn(unit,18),3,-23)+move(turn(unit,48),34,30)
    unit = shape('M-18 -60H18V62H-18Z',AMBER)+oval(0,-60,18,9,COFFEE)+stroke('M-9 -48V55M7 -51V44',RUST,4)
    return move(turn(unit,24),-25,-4)+move(turn(unit,41),24,11)


def bread(toasted):
    art = shape('M-57 60V-18C-99 -87 101 -87 56 -18V60Z',COFFEE if toasted else AMBER)
    art += shape('M-48 52V-22C-88 -77 88 -77 47 -22V52Z',AMBER if toasted else PAPER)
    for index in range(29):
        art += circle(index*71%86-42,index*53%74-30,2+index%3,INK if toasted else SAND)
    return art


def leaves(dry):
    art = ''
    for angle in (-29,-8,14,32):
        blade = shape('M-13 0Q-40 -75 8 -143Q32 -77 13 0Z',SAND if dry else LEAF,INK)
        for offset in (-11,-6,0,6,11):
            blade += stroke(f'M{offset} -4Q{offset*2-4} -71 8 -139',AMBER if dry else '#a1b66d',1.4)
        art += move(turn(blade,angle),0,68)
    return art


def orange_blossom():
    art = turn(leaf(),62)+turn(leaf(),-70)
    for angle in range(0,360,72):
        art += turn(oval(0,-38,20,38,PAPER),angle)
    for angle in range(0,360,20):
        art += turn(stroke('M0 0V-19',GOLD,2)+oval(0,-21,2,4,GOLD),angle)
    return art+circle(0,0,7,LEAF)


def paper(board):
    if board:
        art = shape('M-76 -34L60 -59L78 28L-58 54Z',SAND)+stroke('M-58 65L78 39',INK,4)
        for number in range(10):
            art += stroke(f'M{-58+number*13.5} {64-number*2.6}l4 -11l9 9',INK,2)
        return art
    return shape('M-87 -23Q0 -100 87 -23L0 75Z',PAPER)+stroke('M-77 -26L0 64M-70 -30L0 59',SAND)


def rice():
    art = dish('#efe0b6')
    for index in range(50):
        angle = 2.4*index
        radius = (index+1)**.5*7
        art += move(turn(oval(0,0,7,3,PAPER,'#ceb589'),index*53),cos(angle)*radius,sin(angle)*radius*.65)
    return art


def cup(style='coffee'):
    art = oval(63,0,27,17,PAPER)+oval(63,0,19,9,GLASS)
    art += oval(0,0,69,69,PAPER)+circle(0,0,57,{'water':WATER,'milk':'#faf2d8','tea':AMBER}.get(style,COFFEE),INK)
    if style=='crust':
        for index in range(72):
            angle = index*2.4
            radius = (index+1)**.5*5.8
            art += circle(cos(angle)*radius,sin(angle)*radius,5+index%4,[INK,AMBER,'#97522c'][index%3])
    else:
        art += stroke('M-46 -12Q-35 -44 -9 -46',SAND,3)
    return art


def jar():
    return (shape('M-36 -48H36V-29L47 -18V59H-47V-18L-36 -29Z',STEEL,PINE)
            + box(-44,-63,88,18,PINE)+box(-41,-12,82,53,PAPER)+label(0,23,'？',28,RUST))


def spoon():
    return oval(0,36,20,27,STEEL,PINE)+stroke('M0 10V-69',PINE,8)+stroke('M-11 29L-9 43',PAPER,3)


def rows(items, note):
    art = ''
    for index,(key,value) in enumerate(items):
        top = 15+index*57
        art += box(15,top,530,51,[PAPER,GLASS][index%2])
        art += label(102,top+33,key,21,RUST)+label(195,top+33,value,21,PINE,'start')
    return top+66,art,note


def gallery(items, note):
    width = 560/len(items)
    art = ''
    for index,(name,picture) in enumerate(items):
        center = width*(index+.5)
        art += oval(center,166,width*.29,8,'#e9dcc2','#e9dcc2')
        art += move(picture,center,95,min(1,width/210))
        art += label(center,205,name,21)
    return 227,art,note


def nose(back):
    art = shape('M344 314L339 252Q317 234 318 205L326 113Q329 22 232 14Q134 11 119 90L78 145L90 153H116L113 174L124 180L114 191L124 198Q123 246 177 245L212 246L227 314',SKIN)
    art += shape('M96 152L137 111Q172 54 248 89Q276 115 273 168L266 277H238V148L154 142Z',PAPER)
    art += shape('M95 155L115 130L131 144L108 155Z',PAPER,'none')
    art += shape('M119 179Q179 143 226 169L248 161V209Q210 240 157 204L124 190Z',PAPER,'none')
    art += stroke('M119 179Q179 143 226 169L238 168M125 190L158 206',INK,1.6)
    art += shape('M128 191Q187 166 218 191L238 214L229 237Q207 216 161 211Z',ROSE)
    art += stroke('M159 90Q192 72 225 82',LEAF,10)+stroke('M134 91l11 -1',INK,4)
    art += stroke('M187 109Q214 97 242 109M175 129Q216 117 241 131',SKIN,6)
    route = 'M161 173Q260 182 258 150Q256 91 207 87' if back else 'M44 171Q85 166 113 143Q154 111 198 88'
    art += stroke('M137 144Q187 139 229 148Q242 150 246 163',INK,2)
    art += stroke(route,RUST,3.5,True)
    for top,left,name in [(80,205,'嗅上皮'),(119,223,'鼻腔'),(151,233,'腭'),(180,254,'咽部'),(210,186,'舌')]:
        art += stroke(f'M{left} {top}H399',INK,1.4)+circle(left,top,3,PINE)+label(461,top+7,name)
    art += label(453,277,'鼻后嗅觉' if back else '鼻前嗅觉',23,RUST)
    return 331,art,'头部侧面简图。'+('口腔中的挥发物经咽部进入鼻腔。' if back else '吸气时，气味分子从鼻孔进入鼻腔。')


def cells(taste):
    if taste:
        art = shape('M28 116H125Q140 129 150 116H308V267H28Z',SKIN)
        art += oval(138,189,70,76,PAPER)
        for offset in (-41,-16,10,36):
            art += shape(f'M138 115Q{138+offset*2} 185 {138+offset/2} 245Q{150+offset*2} 184 142 115',ROSE)
            art += stroke(f'M{138+offset/2} 245Q139 263 141 290',PINE,3)
        art += stroke('M131 116h15',WATER,10)
        for left in range(132,147,4):
            art += stroke(f'M{left} 124v-17',PINE,1.8)
        labels = [(43,159,'溶在唾液里的物质'),(116,144,'味孔'),(159,202,'味蕾'),(203,180,'味觉细胞'),(264,143,'神经纤维')]
    else:
        art = box(23,102,273,157,SKIN)+box(23,69,273,38,WATER)
        for left in [70,145,220]:
            art += stroke(f'M{left} 286V91',PINE,3)+oval(left,182,17,35,LEAF)
            for offset in [-25,-12,12,25]:
                art += stroke(f'M{left} 101q{offset} -6 {offset} -18',PINE)
        labels = [(43,159,'气味分子'),(96,236,'纤毛与黏液'),(183,235,'嗅觉神经元'),(278,220,'神经纤维')]
        art += arrow('M197 228v63')
        for left in [85,132,202,245]:
            art += circle(left,87,4,GOLD,RUST)
    for index in range(13):
        art += circle(77+index*41%132,24+(index**2*19)% (77 if taste else 51),4,GOLD,RUST)
    art += circle(159,43,4,GOLD,RUST)
    for top,left,name in labels:
        art += stroke(f'M{left} {top}H320',INK,1.4)+circle(left,top,2.6,PINE)+label(337,top+7,name,21,PINE,'start')
    return 310,art,'味蕾局部示意。味孔朝向口腔。' if taste else '嗅上皮局部放大，黏液一侧朝向鼻腔。箭头表示信号传向嗅球的方向。'


def wheel():
    center = 211
    art = ''
    rings = [('柑橘','橙子','#f0cc91'),('浆果','草莓','#e8b0a3'),('干果','葡萄干','#d8c1cf'),
             ('坚果','榛子','#dac2a2'),('香料','桂皮','#e6b28f'),('花香','茉莉','#ccdbb7')]
    for index,(family,example,colour) in enumerate(rings):
        angle = 60*index
        sector = shape('M0 0L-94 -162.81A188 188 0 0 1 94 -162.81Z',colour,PAPER)
        sector += shape('M0 0L-61 -105.66A122 122 0 0 1 61 -105.66Z',PAPER,colour)
        art += move(turn(sector,angle),center,center)
        for radius,word in [(88,family),(151,example)]:
            art += label(center+radius*sin(angle*pi/180),center-radius*cos(angle*pi/180)+7,word,22)
    art += circle(center,center,49,PINE)+label(center,center+8,'闻香',23,PAPER)
    art += label(478,98,'从内向外',22,RUST)
    for index,item in enumerate(['闻香','柑橘','橙子']):
        top = 166+index*78
        art += label(478,top,item,23)
        if index<2:
            art += arrow(f'M478 {top+14}v35')
    return 422,art,'自编闻香练习轮。六组实物举例，非 SCA 标准轮的译图。'


def spoons(step):
    art = move(cup('crust' if step=='break' else 'coffee'),276,132,1.47)
    if step=='break':
        art += move(turn(spoon(),32),302,68,1.3)+arrow('M218 102Q270 152 330 137')
        art += label(82,131,'拨开粉盖')+label(461,131,'闻湿香')
    else:
        art += move(turn(spoon(),-25),265,74,1.24)+arrow('M372 125Q418 94 450 121')
        art += move(vessel(0,195,AMBER,35),455,18,.83)+label(78,137,'公勺取样')
        art += label(461,219,'个人杯')
    return 264,art,'破渣时闻刚释放的气味，随后撇沫。' if step=='break' else '公勺不入口。取到个人杯后，再用自己的勺品尝。'


def scales():
    art = ''
    for index,(name,count,low,high) in enumerate([('描述性评价　酸味有多强',16,'弱','强'),('情感性评价　酸质好不好',9,'很差','很好')]):
        top = 33+index*126
        art += label(280,top,name,23)
        art += stroke(f'M104 {top+40}H456',PINE,3)
        for tick in range(count):
            left = 104+tick*352/(count-1)
            if index or tick%5==0:
                art += label(left,top+76,str(tick+index),20,PINE)
            if index:
                art += circle(left,top+40,7,PAPER,RUST)
            else:
                art += stroke(f'M{left} {top+31}v18',RUST,3)
        art += label(58,top+47,low)+label(503,top+47,high)
    return 252,art,'上图标强度，下图选品质评分。两位品评者可以都觉得酸味强，却给出不同的酸质分。'


def grid():
    art = ''
    for index,(title,subtitle) in enumerate([('物理评价','生豆的颜色与缺陷'),('描述性评价','酸味有多强'),('情感性评价','酸质给人的印象'),('外在属性评价','产地与批次资料')]):
        left,top = 16+index%2*268,17+index//2*119
        art += box(left,top,259,111,[GLASS,PAPER,SAND,'#e5e8c6'][index])
        art += label(left+129,top+42,title,24,RUST)+label(left+129,top+82,subtitle,21)
    return 265,art,'CVA 的四个观察角度。四栏不相加。'


def schedule():
    art = ''
    for index,(code,start,stop) in enumerate([('杯码','注水','破渣'),('317','00:00','04:00'),('842','00:20','04:20'),('506','00:40','04:40'),('691','01:00','05:00')]):
        top = 12+index*47
        art += box(18,top,524,44,GLASS if not index else PAPER)
        for center,title in zip([102,280,456],[code,start,stop]):
            art += label(center,top+30,title,22)
    return 262,art,'错峰注水示例。时间从第一杯开始注水算起，单位为分、秒。'


def triangle():
    art = ''
    for row,order in enumerate(['甲甲乙','甲乙甲','乙甲甲']):
        for column,kind in enumerate(order):
            left = 97+column*183
            top = 63+row*99
            art += move(cup(),left,top,.64)+label(left,top+8,kind,23,PAPER)
    return 318,art,'给备样者看的三种摆法。交换甲乙，还能得到另外三种。品尝者只看随机杯码。'


def draw(key):
    if key=='orange':
        return gallery([('橘皮油香',shape('M-65 -20Q10 -95 65 31L51 48Q0 -57 -72 12Z',GOLD)+stroke('M-64 4Q0 -69 54 43',PAPER,5)),('果肉酸甜',citrus()),('白瓤微苦',shape('M-65 -36Q0 60 65 -36Q0 109 -65 -36Z',PAPER)+stroke('M-56 -18Q0 73 56 -18',GOLD,4))],'同一只橘子，气味、味道和触感各有来处。')
    if key=='basic':
        return rows([('甜','白糖水'),('酸','稀释的柠檬汁'),('苦','无糖黑咖啡'),('咸','淡盐水'),('鲜','少量味精溶于水')],'日常参照物。柠檬汁和咖啡还带有其他滋味与气味。')
    if key=='threshold':
        return gallery([('甲',cup('water')),('乙',cup('water')),('丙',cup('water'))],'两杯清水，一杯加了橙花水。单看杯子，找不出哪杯有香气。')
    if key=='people':
        return rows([('察觉','这里有一股气味'),('分辨','两杯气味不同'),('命名','这一杯像柚子皮')],'同一种气味，三种不同的判断。')
    if key=='adapt':
        return rows([('刚进店','第一次闻到烘焙气味'),('坐了一会儿','气味似乎变淡'),('出去再回来','又能明显察觉')],'嗅觉适应的日常例子。感觉减弱时，空气里的气味物质未必减少了。')
    if key=='molecules':
        return rows([('芳樟醇','常让人想到花香'),('柠檬烯','常让人想到柑橘皮'),('香草醛','常让人想到香草的甜香')],'单一物质的常见气味联想。几种气味合在一起，印象可能改变。')
    if key=='bias':
        return rows([('不看产地','只接触杯中样品'),('看地理标志','得知咖啡的来源'),('读产地故事','接触更详细的文字介绍')],'同一种咖啡，三组品尝者看到的信息不同。')
    if key=='claim':
        return rows([('像草莓','感官记录与实物参照'),('与草莓发酵','生产者的批次记录'),('加草莓香精','配料表或制作记录')],'三种说法，各自要查的依据。')
    if key=='cups':
        return gallery([('甲 · 1',cup('crust')),('甲 · 2',cup('crust')),('乙 · 1',cup('crust')),('乙 · 2',cup('crust'))],'两款咖啡各泡两杯的家庭练习。专业评估另有杯数要求。')
    if key=='repeat':
        art = ''
        for index,title in enumerate(['分壶','分豆']):
            top = 85+index*157
            art += label(61,top+6,title)
            for offset in range(5):
                center = 133+offset*88
                art += move(cup(),center,top,.49)
                art += stroke(f'M{center} {top-40}v-23',INK)
                if index:
                    art += move(grit(-18,-12,36,20,9),center,top-72)
            if not index:
                art += stroke('M133 22H485',INK)
        return 293,art,'上排先冲一壶再分杯。下排先分豆，再逐杯研磨、冲泡。'
    if key=='tools':
        return gallery([('杯测杯',cup('water')),('杯测勺',spoon()),('洗勺杯',vessel(0,56,WATER))],'杯具的材质与形状尽量一致。')
    if key=='dose':
        return rows([('杯容量','200 毫升，量到杯沿'),('用粉标准','每 150 毫升杯容量用 8.25 克'),('单杯称豆','11 克，单独研磨')],'专业杯测按容器容量定量。这里的 200 毫升不是实际注水量。')
    if key=='temperature':
        return gallery([(str(degree)+' ℃',cup()) for degree in (70,55,40,25)],'实验的四档样品温度。家庭品尝应等到适口，不必照着高温组尝。')
    if key=='cool':
        return rows([('闻香','杯口还能闻到什么'),('入口','酸味和苦味哪一项突出'),('咽下','留下的气味或滋味变了吗')],'在温热和温凉时，各按相同顺序尝一次。')
    if key=='legacy':
        return rows([('七项品质','香气、风味、余味、酸质等'),('三项逐杯查','一致性、干净度、甜度'),('汇总','十项相加，再扣缺陷分')],'旧版百分制杯测表的计分结构。')
    if key=='old':
        return rows([('80 至不足 85','Very Good　很好'),('85 至不足 90','Excellent　优秀'),('90 至 100','Outstanding　杰出')],'旧版评分表的精品级分段。分数必须和所用的评价体系一起读。')
    if key=='score':
        return rows([('谁评的','机构、品评人、评估日期'),('用什么表','旧表、CVA 或赛事规则'),('评的哪一批','批号、烘焙与样品状态')],'读包装上的分数，先核对这三件事。')
    if key=='compare':
        return rows([('同包先比','317 与 506'),('另一包','842 与 691'),('再比两包','哪些差别反复出现')],'示例揭码结果。每一杯的记录都保留。')
    if key=='record':
        return rows([('先写感觉','干粉像橘皮，入口微酸'),('再写变化','凉后酸味更明显'),('最后看标签','对照批次和风味说明')],'自己的第一印象与看过标签后的补记分开写。')
    raise KeyError(key)


PAIRS = {
    'sweet': ('白砂糖',dish(PAPER),'焦糖',caramel(),'先闻后尝。能闻到甜香和能尝到甜味是两件事。'),
    'body': ('水',cup('water'),'牛奶',cup('milk'),'比较液体在舌面流动时的感觉。'),
    'dry': ('浓红茶',cup('tea'),'清水',cup('water'),'先用清水感受口腔原有的润滑程度，再尝红茶。'),
    'reference': ('整只苹果',apple(),'切开后的苹果',cut_apple(),'同一种水果，整只和切开后闻到的气味强度可能不同。'),
    'flowers': ('茉莉',flower(),'玫瑰',flower(True),'花香。图示鲜花，练习用花茶和干花，气味会有差别。'),
    'fruit': ('草莓',strawberry(),'苹果',cut_apple(),'鲜果。先闻完整果实，再闻切面。'),
    'citrus': ('甜橙',citrus(),'柠檬',citrus(True),'柑橘。外皮和果汁分别比较。'),
    'raisin': ('鲜葡萄',grapes(False),'葡萄干',grapes(True),'干果。把果肉撕开，留意干燥后的变化。'),
    'nuts': ('杏仁',nut(False),'榛子',nut(True),'坚果。第一轮选烘烤程度相近的两种。'),
    'cocoa': ('无糖可可粉',dish(COFFEE,True),'黑巧克力',tile(COFFEE),'可可。掰开巧克力，先闻断面。'),
    'caramel': ('蜂蜜',dish(GOLD),'焦糖',caramel(),'甜香。另备白砂糖作对照。'),
    'spice': ('桂皮',spice(False),'丁香',spice(True),'香料。少量分装，避免互相串味。'),
    'toast': ('白面包',bread(False),'烤面包',bread(True),'烘烤。用同一片面包比较。'),
    'green': ('鲜玉米苞叶',leaves(False),'干玉米苞叶',leaves(True),'植物。比较鲜叶与干叶的断口。'),
    'ferment': ('甜酒酿',rice(),'稀释的食醋',dish(AMBER),'发酵气息。分开闻，避免醋气盖过酒酿。'),
    'paper': ('瓦楞纸板',paper(True),'滤纸',paper(False),'纸味。先闻干纸，再比较滤过的水。'),
    'white': ('茉莉',flower(),'橙花',orange_blossom(),'茉莉和橙花的花瓣都是白色的。只说「白花」，还不知道指哪一种香气。'),
}


def drawing(key):
    if key in PAIRS:
        first,picture,second,other,note = PAIRS[key]
        return gallery([(first,picture),(second,other)],note)
    if key=='blind':
        return gallery([(code,jar()) for code in ('453','196','872')],'同形小罐，随机编码。开盖前不看内容物。')
    if key=='home':
        return gallery([(code,cup('crust')) for code in ('317','842','506','691')],'每杯 9 克粉，注水 150 克。杯码只用来区分样品。')
    if key=='finish':
        return rows([('第 5 秒','还有什么香气'),('第 15 秒','哪些滋味没有退'),('第 30 秒','还有香气、滋味或触感吗')],'家庭观察用的三个时间点，不是余味的评分标准。')
    custom = {'front':partial(nose,False),'back':partial(nose,True),'taste':partial(cells,True),
              'receptor':partial(cells,False),'wheel':wheel,'cva':grid,'scale':scales,
              'break':partial(spoons,'break'),'sample':partial(spoons,'sample'),'clock':schedule,'triangle':triangle}
    return custom[key]() if key in custom else draw(key)


def render(number,key):
    height,art,note = drawing(key)
    name = f'sensory{number}'
    marker = (f'<defs><marker id="{name}-tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
              f'<path d="M0 0L6 3L0 6Z" fill="{RUST}"/></marker></defs>')
    return plate(name,number,height,marker+art,note,chapter=12)


KEYS = """
orange receptor front back taste basic sweet body dry finish threshold people adapt
molecules wheel reference flowers fruit citrus raisin nuts cocoa caramel spice toast
green ferment paper white bias claim cups repeat tools dose break sample temperature
cool legacy old cva scale score blind triangle home clock compare record
""".split()
SENSORY_PLATES = {'sensory_map':roadmap}
for number,key in enumerate(KEYS,1):
    SENSORY_PLATES['sensory_'+key] = partial(render,number,key)
