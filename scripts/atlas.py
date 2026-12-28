import json
from pathlib import Path


BASES = {key: data for key, *data in json.loads((Path(__file__).resolve().parents[1] / 'data/atlas_paths.json').read_text())}
PLACES = {
    'world': ('世界咖啡带。浅黄色标出南北回归线之间的纬度，圆点为部分产地。', [
        ('科纳', -155.9, 19.5, 46, 57), ('安提瓜', -90.73, 14.56, 136, 80),
        ('米纳斯', -45, -21, 166, 230), ('耶加雪菲', 38.2, 6.16, 290, 70),
        ('涅里', 36.95, -.42, 315, 211), ('孟连', 99.58, 22.33, 442, 63),
        ('爪哇', 110, -7, 463, 224)]),
    'africa': ('东非高地。标出各国的代表城镇或山地，红色虚线为赤道。', [
        ('哈拉尔', 42.12, 9.31, 467, 66), ('耶加雪菲', 38.2, 6.16, 451, 155),
        ('埃尔贡山', 34.55, 1.12, 184, 148), ('涅里', 36.95, -.42, 429, 227),
        ('鲁文佐里山', 29.88, .39, 101, 207), ('基加利', 30.06, -1.95, 92, 288),
        ('卡扬扎', 29.63, -2.92, 126, 357), ('阿鲁沙', 36.68, -3.39, 430, 335),
        ('姆贝亚', 33.45, -8.91, 322, 444)]),
    'south': ('南美洲。西侧的山地沿安第斯山脉延伸，巴西主产区集中在东部和东南部。', [
        ('安蒂奥基亚', -75.56, 6.25, 232, 44), ('惠兰', -75.3, 2.93, 209, 105),
        ('考卡', -76.61, 2.44, 55, 80), ('洛哈', -79.2, -4, 38, 159),
        ('卡哈马卡', -78.5, -7.16, 80, 239), ('库斯科', -71.97, -13.52, 109, 317),
        ('卡拉纳维', -67.57, -15.83, 221, 354), ('米纳斯吉拉斯', -45.5, -20, 349, 251),
        ('圣埃斯皮里图', -40.6, -19.5, 472, 202), ('圣保罗', -47, -22, 388, 389)]),
    'central': ('墨西哥南部、中美洲与加勒比海西部。古巴与牙买加之间隔着开曼海槽。', [
        ('韦拉克鲁斯', -96.95, 19.45, 105, 37), ('瓦哈卡', -96.72, 17.06, 64, 204),
        ('恰帕斯', -92.63, 16.74, 198, 84), ('古巴东南山地', -76.8, 20, 429, 38),
        ('牙买加蓝山', -76.58, 18.05, 466, 187), ('巴拿马西部', -82.43, 8.78, 280, 329)]),
    'isthmus': ('中美洲局部。从危地马拉西部到巴拿马西部，山地大致平行于太平洋海岸。', [
        ('薇薇特南果', -91.47, 15.32, 100, 40), ('安提瓜', -90.73, 14.56, 62, 177),
        ('阿帕内卡', -89.8, 13.86, 115, 232), ('科潘', -88.78, 14.77, 224, 65),
        ('希诺特加', -86, 13.09, 362, 131), ('塔拉珠', -84, 9.65, 258, 294),
        ('博克特', -82.43, 8.78, 445, 263)]),
    'asia': ('南亚、东南亚及新几内亚岛。两条虚线从上到下分别为北回归线和赤道。', [
        ('卡纳塔克', 75.7, 13.3, 72, 54), ('清迈', 98.99, 18.79, 212, 32),
        ('邦美蜀', 108.04, 12.67, 343, 78), ('苏门答腊', 98.7, 2.6, 139, 144),
        ('爪哇', 110, -7.5, 249, 279), ('苏拉威西', 119.89, -3, 370, 169),
        ('戈罗卡', 145.39, -6.08, 501, 288)]),
    'east': ('中国南部及周边地区。北回归线穿过云南和台湾，海南全岛位于线南。', [
        ('保山', 99.16, 25.11, 70, 44), ('普洱', 100.97, 22.78, 81, 162),
        ('福山', 109.93, 19.83, 246, 136), ('兴隆', 110.2, 18.74, 371, 220),
        ('古坑', 120.56, 23.65, 403, 60), ('阿里山', 120.75, 23.5, 499, 153)]),
    'yunnan': ('滇西与滇南。细线为州市界，点取州府、市区或县城，不能据此推算庄园海拔。', [
        ('德宏 · 芒市', 98.59, 24.43, 87, 123), ('保山', 99.16, 25.11, 300, 63),
        ('临沧', 100.09, 23.88, 413, 165), ('孟连', 99.58, 22.33, 195, 379),
        ('普洱', 100.97, 22.78, 472, 284), ('西双版纳 · 景洪', 100.8, 22, 453, 420)])
}


def origin_map(key):
    west, north, east, south, outline = BASES[key]
    caption, places = PLACES[key]
    scale = 560 / (east - west)
    height = round((north - south) * scale)
    drawing = f'<rect width="560" height="{height}" fill="#d9e6df"/><path d="{outline}" fill="#f6efdd" stroke="#948969" stroke-width=".8"/>'
    if key == 'africa':
        drawing += f'<path d="{BASES["lakes"][-1]}" fill="#a7c8c2" stroke="#558980" stroke-width=".8"/>'
    if key == 'world':
        drawing += f'<rect y="{(north-23.44)*scale}" width="560" height="{46.88*scale}" fill="#dfac48" opacity=".38"/>'
    for latitude, label in [(23.44, '北回归线'), (0, '赤道'), (-23.44, '南回归线')]:
        if key in ('world', 'africa', 'east', 'asia') and south < latitude < north:
            top = (north - latitude) * scale
            drawing += f'<path d="M0 {top}h560" stroke="#ab5638" stroke-dasharray="5 4"/>'
            if key == 'world':
                drawing += f'<text x="10" y="{top-4}" font-size="18">{label}</text>'
    for name, longitude, latitude, left, top in places:
        point = f'{(longitude-west)*scale:.1f} {(north-latitude)*scale:.1f}'
        drawing += f'<path d="M{point}L{left} {top}" stroke="#754728" stroke-width="1.4"/>'
    for name, longitude, latitude, left, top in places:
        radius = 1.7 if name in ('古坑', '阿里山') else 4
        drawing += f'<circle cx="{(longitude-west)*scale:.1f}" cy="{(north-latitude)*scale:.1f}" r="{radius}" fill="#aa3921"/>'
        width = len(name) * 21 + 6
        drawing += f'<rect x="{left-width/2}" y="{top-13}" width="{width}" height="26" rx="4" fill="#f8f3e5" opacity=".95"/>'
        drawing += f'<text x="{left}" y="{top+7}" text-anchor="middle" font-size="21">{name}</text>'
    return drawing, caption, height


def harvest_calendar():
    seasons = [
        ('埃塞俄比亚', '100000000111'), ('肯尼亚', '100022000011'), ('卢旺达', '001111100000'),
        ('巴西', '000011111000'), ('考卡 · 农场', '200111000022'), ('哥斯达黎加', '111000000011'),
        ('危地马拉', '111100000111'), ('北苏门答腊', '022220001111'), ('孟连 · 班卡', '111000000011')]
    drawing = '<g font-size="20"><text x="13" y="30">采收月份</text>'
    for month in range(12):
        drawing += f'<text x="{172+33*month}" y="30" text-anchor="middle">{month+1}</text>'
    for row, (name, season) in enumerate(seasons):
        top = 46 + row * 39
        drawing += f'<text x="12" y="{top+22}">{name}</text>'
        for column, status in enumerate(season):
            color = ('#e1dac6', '#23614b', '#bc652e')[int(status)]
            drawing += f'<rect x="{157+33*column}" y="{top}" width="30" height="30" rx="3" fill="{color}"/>'
            if status == '2':
                drawing += f'<circle cx="{172+33*column}" cy="{top+15}" r="4" fill="white"/>'
    return drawing + '</g>', '深绿为采收期，带白点的赭色为另一季。考卡农场的记录未分主次。跨年时要把左右两端接起来看。', 403
