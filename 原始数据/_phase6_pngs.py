"""Phase 6 (Ch6 产品稀缺性) PNG 图表。
数据来源：27 场访谈整合（含汤臣高尔夫业主深访 2 小时 + 浦东别墅商圈调研）+ 公开报道。
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from matplotlib.patches import FancyBboxPatch

mpl.rcParams['font.sans-serif'] = ['PingFang HK', 'Heiti TC', 'Songti SC', 'Arial']
mpl.rcParams['axes.unicode_minus'] = False

OUT_DIR = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/图表"

ACCENT = '#1F3864'
HIGHLIGHT = '#C00000'
MUTED = '#A6A6A6'
INK = '#1a1a1a'

# ========================================
# 15 - 上海别墅板块"一江一山两国宾"地理框架
# ========================================
fig, ax = plt.subplots(figsize=(15, 9))
plt.subplots_adjust(left=0.03, right=0.97, top=0.85, bottom=0.06)

# 三大板块布局
plates = [
    {
        'name': '西郊别墅板块',
        'sub': '浦西国宾馆区 · 上海最早富人区',
        'tag': '老钱 + 江浙第一代 + 港台 + 政界关联',
        'color': ACCENT,
        'x_band': (0.02, 0.34),
        'y_band': (0.10, 0.78),
        'projects': [
            ('檀宫', '18 套 · 4 亩/套', '上海别墅终极符号'),
            ('明苑别墅', '200+ 户 · 0.3-0.4 容积率', '年成交 5-7 套 · 均价 1 亿+'),
            ('夏都花园', '60 栋 · 31 可售', '600 平+ 独栋'),
            ('温莎豪园', '高管+外国领事', '不对外卖'),
            ('宁国府邸', '1500 平+ · 占地 2418 平', '"碉堡"立面'),
            ('鼎邦丽池', '地中海风格', '2016 毛坯'),
        ],
    },
    {
        'name': '浦东内中环别墅板块',
        'sub': '联洋 · 碧云 · 东郊 三板块 · 约 3000 户独栋',
        'tag': '新贵主力 · 半导体/金融/企业家',
        'color': '#5B7FA8',
        'x_band': (0.36, 0.68),
        'y_band': (0.10, 0.78),
        'projects': [
            ('联洋', '中等容积率 · 世纪公园', '九间堂/御翠园/四季雅苑'),
            ('碧云', '低容积率 (0.8) · 国际学校密集', '碧云尊邸/维之凯亚/云间绿大地'),
            ('东郊', '极低容积率 (0.2-0.3)', '东郊花园/合生东郊/东郊壹号'),
            ('汤臣高尔夫', '481 户 · 内环内唯一球场', '土地在产证 · 80 万方球场'),
            ('御翠园', '366 户 · 内环内唯一别墅', '256-1069 平跨度极大'),
            ('九间堂', '仅 20+ 户', '内环内唯一千平独栋 · 符号'),
        ],
    },
    {
        'name': '佘山别墅板块',
        'sub': '一山 · 外环外低密度别墅',
        'tag': '度假属性 · 低单价 · 通勤距离最远',
        'color': '#9DC3E6',
        'x_band': (0.70, 0.97),
        'y_band': (0.10, 0.78),
        'projects': [
            ('佘山高尔夫', '外环外 · 度假休闲', '低单价大面积'),
            ('佘山地中海', '外籍 + 度假客群', '物业自治'),
            ('优山美地', '海派欧式风格', '换手率较低'),
            ('紫园', '低密度独栋', '高端度假定位'),
        ],
    },
]

for plate in plates:
    x_left, x_right = plate['x_band']
    y_bot, y_top = plate['y_band']
    w, h = x_right - x_left, y_top - y_bot

    # 板块底色
    rect_bg = FancyBboxPatch((x_left, y_bot), w, h,
                             boxstyle="round,pad=0.005",
                             facecolor=plate['color'], alpha=0.06,
                             edgecolor=plate['color'], linewidth=1.5,
                             transform=ax.transAxes)
    ax.add_patch(rect_bg)

    # 板块标题
    ax.text(x_left + w / 2, y_top - 0.04, plate['name'],
            fontsize=14, fontweight='bold', color=plate['color'],
            ha='center', va='center', transform=ax.transAxes)
    ax.text(x_left + w / 2, y_top - 0.08, plate['sub'],
            fontsize=9, color='#666',
            ha='center', va='center', transform=ax.transAxes)
    ax.text(x_left + w / 2, y_top - 0.115, plate['tag'],
            fontsize=8.5, color=plate['color'], style='italic',
            ha='center', va='center', transform=ax.transAxes)

    # 楼盘卡片（垂直排列）
    n = len(plate['projects'])
    card_area_top = y_top - 0.155
    card_area_bot = y_bot + 0.025
    card_area_h = card_area_top - card_area_bot
    gap = 0.008
    card_h = (card_area_h - (n - 1) * gap) / n
    card_x = x_left + 0.012
    card_w = w - 0.024

    for i, (proj, key, detail) in enumerate(plate['projects']):
        y_card_top = card_area_top - i * (card_h + gap)
        y_card_bot = y_card_top - card_h

        proj_rect = FancyBboxPatch((card_x, y_card_bot), card_w, card_h,
                                   boxstyle="round,pad=0.003",
                                   facecolor='white', edgecolor=plate['color'],
                                   linewidth=0.8, transform=ax.transAxes)
        ax.add_patch(proj_rect)

        ax.text(card_x + 0.008, y_card_bot + card_h * 0.72, proj,
                fontsize=10.5, fontweight='bold', color=plate['color'],
                ha='left', va='center', transform=ax.transAxes)
        ax.text(card_x + 0.008, y_card_bot + card_h * 0.42, key,
                fontsize=8.5, color=INK,
                ha='left', va='center', transform=ax.transAxes)
        ax.text(card_x + 0.008, y_card_bot + card_h * 0.16, detail,
                fontsize=7.5, color='#666', style='italic',
                ha='left', va='center', transform=ax.transAxes)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xticks([])
ax.set_yticks([])
for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

# 标题区
fig.text(0.03, 0.94, '上海别墅板块：一江一山两国宾',
         fontsize=16, fontweight='bold', color=INK)
fig.text(0.03, 0.905,
         '一江（黄浦江沿江平层）· 一山（佘山）· 两国宾（东郊宾馆 + 西郊宾馆）· 三大别墅板块',
         fontsize=10.5, color='#666')
fig.text(0.03, 0.872,
         '别墅决策逻辑：跨商圈横向比 (不在意 1-2 公里距离) · 保值性 + 流通性 > 地段身份',
         fontsize=9.5, color=MUTED, style='italic')

fig.text(0.03, 0.02,
         '数据来源: 丽兹行新房团队 27 场访谈 (含汤臣高尔夫业主深访 2 小时 + 浦东别墅商圈全景调研, 2026.05); 克而瑞 + 上海中原。整个浦东内中环独栋约 3000 户; 西郊明苑年成交 5-7 套。',
         fontsize=8, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/15_上海别墅板块一江一山两国宾.png", dpi=200, facecolor='white')
print("saved 15_上海别墅板块一江一山两国宾")
plt.close()

print("\n=== Phase 6 PNG 完成 ===")
