"""Phase 7 (Ch7 买家结构与对标) PNG 图表。
数据来源：27 场访谈整合 + 胡润 + GFCI + Knight Frank PIRI 100 + 公开报道。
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
# 16 - 上海豪宅五类买家结构
# ========================================
fig, ax = plt.subplots(figsize=(14, 8))
plt.subplots_adjust(left=0.04, right=0.96, top=0.85, bottom=0.08)

buyers = [
    {
        'name': '老上海人',
        'share': '占比下降',
        'color': '#A6A6A6',
        'features': [
            '地段执念极强',
            '认 "恒富" (法租界梧桐区)',
            '跨区置换心理障碍大',
            '认开发商品牌',
            '部分老上海人不认可浦东',
        ],
        'projects': '衡复 · 老静安 · 西郊',
    },
    {
        'name': '新上海人 (含江浙)',
        'share': '占比上升 · 主力 (60%+)',
        'color': ACCENT,
        'features': [
            '首选新天地 + 陆家嘴名片',
            '江浙企业家爱江景 (有水有财)',
            '对其他地段不太认可',
            '熟悉上海市场',
            '主要买家来源',
        ],
        'projects': '新天地 · 陆家嘴 · 北外滩 · 徐汇滨江',
    },
    {
        'name': '江浙沪父母 (异地)',
        'share': '增量主力',
        'color': '#5B7FA8',
        'features': [
            '为留学归国子女配置婚房',
            '从苏南五城+杭甬高铁直达',
            '上海大都市圈 14 城同城化',
            '消费决策慢但金额大',
            '与"新上海人"客群有交叠',
        ],
        'projects': '黄浦核心区 + 徐汇 + 浦东',
    },
    {
        'name': '外地北方客户',
        'share': '增量来源',
        'color': '#9DC3E6',
        'features': [
            '对地段无感',
            '看重产品 / 装修 / 性价比',
            '容易被"现杀"（3 周内成交）',
            '资金多为全款',
            '新疆/东北/华北富豪',
        ],
        'projects': '汤臣 · 凯旋门 · 星河湾',
    },
    {
        'name': '外籍 + 港台',
        'share': '存量基本盘',
        'color': '#F4A582',
        'features': [
            '早期翠湖一-三期主力',
            '不限购时代多套购入',
            '现以居住为主',
            '认港企开发商建筑质量',
            '部分因止损撤离',
        ],
        'projects': '翠湖一-三期 · 古北 · 西郊',
    },
]

n = len(buyers)
gap = 0.012
card_w = (1.0 - 2 * gap - (n - 1) * gap) / n
y_top = 0.78
y_bot = 0.10

for i, buyer in enumerate(buyers):
    x_left = gap + i * (card_w + gap)
    x_center = x_left + card_w / 2

    # 主卡片
    rect = FancyBboxPatch((x_left, y_bot), card_w, y_top - y_bot,
                          boxstyle="round,pad=0.004",
                          facecolor='white', edgecolor=buyer['color'],
                          linewidth=1.8, transform=ax.transAxes)
    ax.add_patch(rect)

    # 顶部条带 (色块)
    band_h = 0.10
    band_rect = FancyBboxPatch((x_left, y_top - band_h), card_w, band_h,
                                boxstyle="round,pad=0.004",
                                facecolor=buyer['color'], alpha=0.85,
                                edgecolor='none', transform=ax.transAxes)
    ax.add_patch(band_rect)

    # 标题
    ax.text(x_center, y_top - band_h * 0.30, buyer['name'],
            fontsize=13, fontweight='bold', color='white',
            ha='center', va='center', transform=ax.transAxes)
    ax.text(x_center, y_top - band_h * 0.72, buyer['share'],
            fontsize=9, color='white',
            ha='center', va='center', transform=ax.transAxes)

    # 特征列表
    feat_top = y_top - band_h - 0.025
    for j, feat in enumerate(buyer['features']):
        ax.text(x_left + 0.012, feat_top - j * 0.058, f'• {feat}',
                fontsize=9, color=INK,
                ha='left', va='top', transform=ax.transAxes)

    # 主选项目 (底部)
    ax.text(x_center, y_bot + 0.040, '主选商圈：',
            fontsize=8, color=MUTED,
            ha='center', va='center', transform=ax.transAxes)
    ax.text(x_center, y_bot + 0.018, buyer['projects'],
            fontsize=8.5, color=buyer['color'], fontweight='bold', style='italic',
            ha='center', va='center', transform=ax.transAxes)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xticks([])
ax.set_yticks([])
for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

fig.text(0.04, 0.93, '上海豪宅五类买家结构',
         fontsize=16, fontweight='bold', color=INK)
fig.text(0.04, 0.895,
         '老上海人占比持续下降 · 新上海人 + 江浙沪父母 + 外地客成为主力（新房项目 60%+）',
         fontsize=10.5, color='#666')

fig.text(0.04, 0.025,
         '数据来源: 丽兹行新房团队 27 场访谈 (2026.05) + 各项目网签客户画像数据 + 胡润 2024 财富报告。占比为定性方向，具体项目以官方数据为准。',
         fontsize=8, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/16_上海豪宅五类买家结构.png", dpi=200, facecolor='white')
print("saved 16_上海豪宅五类买家结构")
plt.close()


# ========================================
# 17 - 上海 vs 国际五城豪宅对标矩阵
# ========================================
fig, ax = plt.subplots(figsize=(14, 8))
plt.subplots_adjust(left=0.04, right=0.96, top=0.85, bottom=0.08)

# 矩阵数据：上海 vs 纽约/伦敦/东京/香港/新加坡
cities = ['上海 Shanghai', '纽约 New York', '伦敦 London', '东京 Tokyo', '香港 HK', '新加坡 SG']

metrics = [
    {
        'name': 'GFCI 39 综合排名',
        'data': ['第 6 (743)', '第 1 (767)', '第 2 (766)', '第 10 (739)', '第 3 (765)', '第 4 (764)'],
        'highlight': [True, False, False, False, False, False],
    },
    {
        'name': 'GaWC 等级',
        'data': ['Alpha+', 'Alpha++', 'Alpha++', 'Alpha+', 'Alpha+', 'Alpha+'],
        'highlight': [True, False, False, False, False, False],
    },
    {
        'name': 'PIRI 100 2025 年涨幅',
        'data': ['-5.0% (第 95)', '-', '-', '亚太最快', '-2.1%', '-'],
        'highlight': [True, False, False, False, False, False],
    },
    {
        'name': '人均 GDP (USD)',
        'data': ['~3.2 万', '~10 万+', '~6 万+', '~4 万', '~5 万+', '~8 万'],
        'highlight': [True, False, False, False, False, False],
    },
    {
        'name': '豪宅顶级单价 (元/㎡)',
        'data': ['18-30 万 (核心)', '12-30 万', '15-40 万', '8-20 万', '20-50 万', '12-25 万'],
        'highlight': [True, False, False, False, False, False],
    },
    {
        'name': '客户全球化程度',
        'data': ['江浙沪 60%+', '全球资本', '全球资本', '本地为主', '内地+全球', '内地+东南亚'],
        'highlight': [True, False, False, False, False, False],
    },
]

n_metrics = len(metrics)
n_cities = len(cities)

# 标题行
header_y = 0.78
row_h = 0.10
col_w = (1.0 - 0.18 - 0.02) / n_cities

# 城市表头
for i, city in enumerate(cities):
    x_left = 0.18 + i * col_w
    color = ACCENT if i == 0 else MUTED
    fontw = 'bold' if i == 0 else 'normal'
    ax.text(x_left + col_w / 2, header_y + 0.04, city,
            fontsize=10, fontweight=fontw, color=color,
            ha='center', va='center', transform=ax.transAxes)

# 横向分隔线
ax.plot([0.02, 0.98], [header_y, header_y], color=MUTED,
        linewidth=1, transform=ax.transAxes)

# 数据行
for j, metric in enumerate(metrics):
    y = header_y - (j + 1) * row_h
    # 指标名 (左侧)
    ax.text(0.04, y, metric['name'],
            fontsize=10.5, fontweight='bold', color=INK,
            ha='left', va='center', transform=ax.transAxes)
    # 各城市值
    for i, val in enumerate(metric['data']):
        x_left = 0.18 + i * col_w
        x_center = x_left + col_w / 2
        is_sh = (i == 0)
        color = HIGHLIGHT if is_sh else INK
        fontw = 'bold' if is_sh else 'normal'
        fontsize = 10 if is_sh else 9.5
        ax.text(x_center, y, val,
                fontsize=fontsize, fontweight=fontw, color=color,
                ha='center', va='center', transform=ax.transAxes)
    # 行底分隔线
    if j < n_metrics - 1:
        ax.plot([0.02, 0.98], [y - row_h / 2, y - row_h / 2], color='#e8e8e8',
                linewidth=0.5, transform=ax.transAxes)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xticks([])
ax.set_yticks([])
for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

fig.text(0.04, 0.93, '上海 vs 国际五城豪宅对标矩阵',
         fontsize=16, fontweight='bold', color=INK)
fig.text(0.04, 0.895,
         '六维度横向对标 · 上海在金融能级+顶级单价已并肩国际前列，但客户结构仍偏国内化',
         fontsize=10.5, color='#666')

fig.text(0.04, 0.025,
         '数据来源: Z/Yen GFCI 39 (2026.03) + 拉夫堡 GaWC 2024 + Knight Frank PIRI 100 2025 + 各市统计局 + 公开报道汇总。"-" 表示该指标未公开同口径数据。',
         fontsize=8, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/17_上海vs国际五城对标矩阵.png", dpi=200, facecolor='white')
print("saved 17_上海vs国际五城对标矩阵")
plt.close()

print("\n=== Phase 7 PNG 完成 ===")
