from pathlib import Path
from html import escape, unescape
import re
from plates import diagrams
from ratios import guide

root = Path(__file__).resolve().parents[1]
sources = root / 'manuscript'
public = root / 'docs'
parts = {1: '咖啡与人类', 4: '从咖啡树到咖啡豆', 8: '冲煮与品鉴'}
chapter_count = 14
appendices = ('A', 'B', 'C', 'D')
captions = [
    '航船 · 咖啡壶 · 手摇磨', '意式吧台 · 喫茶店 · 北欧咖啡馆', '罐装咖啡 · 外带杯 · 手冲壶',
    '白花 · 成熟果 · 果实剖面', '林下栽培 · 山地咖啡园 · 成行种植', '晒床 · 水槽 · 带壳豆',
    '滚筒 · 取样勺 · 冷却盘', '刀盘 · 秤与水 · 折射仪', '折纸 · 注水 · 分享壶',
    '浓缩 · 蒸汽 · 奶泡', '法压壶与虹吸壶', '杯测碗 · 啜吸勺 · 香气参照物',
]

def illustration(match, number):
    kind, slot, alt, label = match.groups()
    caption = f'<figcaption>{label}</figcaption>' if label else ''
    if kind in ('history', 'culture', 'waves', 'tree', 'origin', 'mill'):
        sheet, row = divmod(int(slot), 3)
        asset = 'history.jpg' if kind == 'history' else f'{kind}{sheet+1}.jpg'
        return f'<figure class="{kind}"><div><img src="{asset}" loading="lazy" style="top:-{row*100}%" alt="{alt or label}"></div>{caption}</figure>'
    sheet, position = divmod(number-1, 6)
    row, column = divmod(position, 2)
    asset = sheet + 1 + 3*int(slot)
    return f'<figure class="scene"><div><img loading="lazy" src="scenes{asset}.jpg" style="top:-{row*100}%;left:-{column*100}%" alt="{alt or label}"></div>{caption}</figure>'

navigation = []

def glossary(body):
    names = {}

    def record(match):
        english = match[2]
        key = 'term-' + re.sub('[^a-z0-9]+', '-', english.lower()).strip('-')
        for name in re.split(' · | / ', english):
            names[name] = key
        return f'<p class="term" id="{key}">{match[1]}<i>{english}</i>'

    body = re.sub(r'<p class="term">(.+?)<i>(.+?)</i>', record, body)
    links = ''.join(f'<a href="#{names[name]}">{name}</a>' for name in sorted(names, key=str.casefold))
    return body.replace('<div class="az"></div>', f'<div class="az">{links}</div>')


chapters = []
labels = [f'{number:02}' for number in range(1, chapter_count+1)]
for label in [*labels, *appendices]:
    number = int(label) if label.isdigit() else None
    if number in parts or label == appendices[0]:
        part = parts[number] if number else '附录'
        navigation.append(f'<h3>{part}</h3>')
    source = guide() if label == 'C' else (sources / f'{label}.html').read_text().strip()
    heading = re.match(r'<h2>(.*?)</h2>', source)
    title = heading[1]
    body = source[heading.end():]
    if label == 'A':
        body = glossary(body)
    anchor = f'chapter{number}' if number else f'appendix-{label}'
    navigation.append(f'<a href="#{anchor}"><b>{label}</b>{title}</a>')
    plate = ''
    if number and 2 < number <= len(captions):
        sheet, row = divmod(number-1, 3)
        plate = f'<figure class="plate"><div><img loading="lazy" src="atlas{sheet+1}.jpg" style="top:-{row*100}%" alt="{captions[number-1]}"></div><figcaption>图版 {label}　{captions[number-1]}</figcaption></figure>'
        if number == 11:
            plate = '<figure class="pair"><div><img src="atlas4.jpg" alt="法压壶"></div><div><img src="atlas4.jpg" alt="虹吸壶"></div><figcaption>图版 11　法压壶与虹吸壶</figcaption></figure>'
    if '<figure data-plate></figure>' in body:
        body = body.replace('<figure data-plate></figure>', plate, 1)
    else:
        body = body.replace('<h3>', plate + '<h3>', 1)
    body = re.sub(r'<figure data-(history|culture|waves|tree|origin|mill|scene)="(\d+)"(?: data-alt="([^"]+)")?>([^<]*)</figure>',
                  lambda match: illustration(match, number), body)
    body = re.sub(r'<figure data-plot="(\w+)"></figure>', lambda match: diagrams(match[1]), body)
    references = {}
    for url, attrs, name in re.findall(r'<a\b[^>]*href="(https?://[^"]+)"([^>]*)>(.*?)</a>', body, re.S):
        citation = re.search(r'data-cite="([^"]+)"', attrs)
        citation_title = citation[1] if citation else re.sub('<[^>]+>', '', name)
        references.setdefault(escape(unescape(url)), escape(unescape(citation_title)))
    if references:
        links = ''.join(f'<li>{name}<br><a href="{url}">{url}</a></li>' for url, name in references.items())
        body += f'<section class="sources"><h3>{label}　资料索引</h3><ol>{links}</ol></section>'
    body = re.sub(r'(<table\b.*?</table>)', r'<div class="scroll" tabindex="0">\1</div>', body, flags=re.S)
    sections = []
    for index, item in enumerate(re.split(r'(?=<h3>)',body)):
        key = f'{anchor}-{index}'
        if index:
            prefix = f'{number}.{index}　' if number and number <= 5 and not item.startswith(f'<h3>{label}　资料索引') else ''
            item = item.replace('<h3>',f'<h3 id="{key}">{prefix}',1)
        sections.append(item)
    chapters.append(f'<article id="{anchor}"><header><small>{part}　/　{label}</small><h2>{title}</h2></header>{"".join(sections)}</article>')

book = (root / 'layout.html').read_text().replace('<!--nav-->', ''.join(navigation)).replace('<!--book-->', '\n'.join(chapters))
ids = re.findall(r'\bid="([^"]+)"',book)
assert len(set(ids)) == len(ids)
missing = set(re.findall(r'href="#([^"]+)"',book)) - set(ids)
assert not missing, missing
(public / 'index.html').write_text(book)
print('汉字',len(re.findall('[一-鿿]',re.sub('<[^>]+>', '', ''.join(chapters)))), '表格',book.count('<table'), '链接',book.count('https://'))
