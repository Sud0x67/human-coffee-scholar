from pathlib import Path
from html import escape, unescape
import re
from plates import diagrams
from ratios import guide

root = Path(__file__).resolve().parent
sources = root / 'manuscript'
public = root / 'docs'
parts = ['咖啡的起源与故事', '从产地到杯中的旅程', '冲煮的艺术与科学', '当代咖啡品牌图鉴', '咖啡行业洞察', '附录']
starts = [1, 4, 8, 13, 16, 19]
captions = [
    '航船 · 咖啡壶 · 手摇磨', '意式吧台 · 喫茶店 · 北欧咖啡馆', '罐装咖啡 · 外带杯 · 手冲壶',
    '白花 · 成熟果 · 果实剖面', '林下栽培 · 山地咖啡园 · 成行种植', '晒床 · 水槽 · 带壳豆',
    '滚筒 · 取样勺 · 冷却盘', '刀盘 · 秤与水 · 折射仪', '折纸 · 注水 · 分享壶',
    '浓缩 · 蒸汽 · 奶泡', '法压壶 · 摩卡壶 · 虹吸壶', '杯测碗 · 啜吸勺 · 香气参照物',
    '街角店 · 包装袋 · 甜点风味咖啡', '外带窗口 · 椰乳咖啡 · 瓶装饮品', '磨豆机 · 咖啡机 · 滤杯',
    '麻袋 · 货船 · 样品烘焙', '动线 · 杯具 · 小票', '出杯 · 评鉴 · 比赛'
]
navigation = []
chapters = []
for number in range(1, 25):
    label = f'{number:02}' if number < 19 else chr(65 + number - 19)
    if number in starts:
        part = parts[starts.index(number)]
        navigation.append(f'<h3>{part}</h3>')
    source = guide() if label == 'E' else (sources / f'{label}.html').read_text().strip()
    heading = re.match(r'<h2>(.*?)</h2>', source)
    title = heading[1]
    body = source[heading.end():]
    anchor = f'chapter{number}'
    navigation.append(f'<a href="#{anchor}"><b>{label}</b>{title}</a>')
    plate = ''
    if number < 19:
        sheet, row = divmod(number-1, 3)
        plate = f'<figure class="plate"><div><img loading="lazy" src="atlas{sheet+1}.jpg" style="top:-{row*100}%" alt="{captions[number-1]}"></div><figcaption>图版 {label}　{captions[number-1]}</figcaption></figure>'
    body = body.replace('<h3>', plate + '<h3>', 1)
    if number == 14:
        body += (sources / 'coconut.html').read_text().replace('<section ', '<section id="coconut" ', 1)
    body = body.replace('</table>', '</table>' + diagrams(number), 1)
    references = {}
    for url, name in re.findall(r'<a\b[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', body, re.S):
        references.setdefault(escape(unescape(url)), re.sub('<[^>]+>', '', name))
    if references:
        links = ''.join(f'<li>{name}<br><a href="{url}">{url}</a></li>' for url, name in references.items())
        body += f'<section class="sources"><h3>{label}　资料索引</h3><ol>{links}</ol></section>'
    body = re.sub(r'(<table\b.*?</table>)', r'<div class="scroll" tabindex="0">\1</div>', body, flags=re.S)
    sections = []
    for index, item in enumerate(re.split(r'(?=<h3>)',body)):
        key = f'{anchor}-{index}'
        if index:
            item = item.replace('<h3>',f'<h3 id="{key}">',1)
        sections.append(item)
    chapters.append(f'<article id="{anchor}"><header><small>{part}　/　{label}</small><h2>{title}</h2></header>{"".join(sections)}</article>')

book = (root / 'layout.html').read_text().replace('<!--nav-->', ''.join(navigation)).replace('<!--book-->', '\n'.join(chapters))
ids = re.findall(r'\bid="([^"]+)"',book)
assert len(set(ids)) == len(ids)
missing = set(re.findall(r'href="#([^"]+)"',book)) - set(ids)
assert not missing, missing
(public / 'index.html').write_text(book)
print('汉字',len(re.findall('[一-鿿]',re.sub('<[^>]+>', '', ''.join(chapters)))), '表格',book.count('<table'), '链接',book.count('https://'))
