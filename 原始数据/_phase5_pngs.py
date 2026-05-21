"""Phase 5 (Ch5 商圈古今未来) PNG 图表 v2。
数据来源：27 场访谈整合（访谈洞察总结 v2）+ 公开报道。
v2 调整：第一梯队加西郊；第二梯队加花木-塘桥；别墅深度分析移至 Ch6。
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
# 14 - 上海豪宅平层商圈分梯队全景 v2 (15 商圈)
# ========================================
fig, ax = plt.subplots(figsize=(16, 10))
plt.subplots_adjust(left=0.03, right=0.97, top=0.86, bottom=0.06)

tiers = [
    {
        'name': '第一梯队 · 核心区豪宅地标 (5 商圈)',
        'subtitle': '价格 15-30 万/㎡ · 全国客群认可 · 抗跌性最强',
        'color': ACCENT,
        'y_band': (0.66, 0.91),
        'cards': [
            ('新天地', '宇宙中心 · 三文化叠加', '20-30 万/㎡ · 翠湖/壹号院/金陵华庭'),
            ('静安寺', '老钱核心 · 衡复延伸', '15-25 万/㎡ · 嘉里中心 + 静安别墅'),
            ('淮海路-衡复', '法租界腹地 · 老钱大本营', '15-25 万/㎡ · 风貌别墅集中'),
            ('陆家嘴', '金融中心 · 一线江景', '12-30 万/㎡ · 汤臣/中粮/财富/凯旋门'),
            ('西郊', '上海最早富人区 · 两国宾之西', '亿级别墅主市场 · 檀宫/明苑/夏都'),
        ],
    },
    {
        'name': '第二梯队 · 新兴 / 重塑中的高端商圈 (7 商圈)',
        'subtitle': '价格 10-22 万/㎡ · 全国化客群 + 本地置换共同支撑',
        'color': '#5B7FA8',
        'y_band': (0.36, 0.61),
        'cards': [
            ('徐汇-徐汇滨江', '艺术 + 运动 + 宠物友好', '12-22 万/㎡ · 安澜上海/海珀外滩'),
            ('北外滩', '央企接棒 · 新供应集中', '15-19 万/㎡ · 海泰/长滩外滩'),
            ('董家渡', '滨江新增长极 · 三盘鼎立', '12-17 万/㎡ · 黄浦湾/融创/华润九里'),
            ('前滩', '浦东新天地 · 学区强', '12-16 万/㎡ · 惠灵顿学校'),
            ('古北', '涉外居住地 · 老钱 + 外籍', '10-15 万/㎡ · 古北壹号'),
            ('豫园-老城厢', '老上海底蕴 · 蓝绿丝带枢纽', '13-22 万/㎡ · 陆香园'),
            ('花木-塘桥', '浦东低密度生活圈 · 性价比', '10-15 万/㎡ · 仁恒/九龙仓壹拾八'),
        ],
    },
    {
        'name': '第三梯队 · 新兴板块 / 未来规划 (3 商圈)',
        'subtitle': '价格 5-12 万/㎡ · 政策红利 + 产业人才驱动 · 长周期布局',
        'color': '#9DC3E6',
        'y_band': (0.08, 0.30),
        'cards': [
            ('临港新片区', '自贸 + 科创 + 人才落户红利', '5-10 万/㎡ · 7+5+4 产业体系'),
            ('张江', '科技人才聚居 · 集成电路+生医', '7-12 万/㎡ · 双子塔高科技产业'),
            ('大虹桥', '长三角枢纽 · 跨城客群', '6-10 万/㎡ · 商务 + 居住一体'),
        ],
    },
]

for tier in tiers:
    y_bot, y_top = tier['y_band']
    ax.axhspan(y_bot, y_top, color=tier['color'], alpha=0.06)

    # 梯队标题
    ax.text(0.015, y_top - 0.022, tier['name'],
            fontsize=13, fontweight='bold', color=tier['color'],
            transform=ax.transAxes)
    ax.text(0.015, y_top - 0.055, tier['subtitle'],
            fontsize=9.5, color='#666',
            transform=ax.transAxes)

    # 商圈卡片
    n = len(tier['cards'])
    card_top = y_top - 0.082
    card_bot = y_bot + 0.02
    card_height = card_top - card_bot
    gap = 0.008
    avail_w = 1.0 - 2 * gap
    card_width = (avail_w - (n - 1) * gap) / n

    # 字号根据卡片数自适应
    if n == 5:
        name_size, def_size, detail_size = 14, 10, 8.5
    elif n == 7:
        name_size, def_size, detail_size = 12, 9, 7.5
    else:
        name_size, def_size, detail_size = 14, 10, 8.5

    for i, (name, definition, detail) in enumerate(tier['cards']):
        x_left = gap + i * (card_width + gap)
        x_center = x_left + card_width / 2

        rect = FancyBboxPatch((x_left, card_bot), card_width, card_height,
                              boxstyle="round,pad=0.003",
                              facecolor='white', edgecolor=tier['color'],
                              linewidth=1.3, transform=ax.transAxes)
        ax.add_patch(rect)

        ax.text(x_center, card_bot + card_height * 0.78, name,
                fontsize=name_size, fontweight='bold', color=tier['color'],
                ha='center', va='center', transform=ax.transAxes)
        ax.text(x_center, card_bot + card_height * 0.48, definition,
                fontsize=def_size, color=INK,
                ha='center', va='center', transform=ax.transAxes)
        ax.text(x_center, card_bot + card_height * 0.18, detail,
                fontsize=detail_size, color='#666', style='italic',
                ha='center', va='center', transform=ax.transAxes)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xticks([])
ax.set_yticks([])
for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

# 主标题与副标题
fig.text(0.03, 0.945, '上海豪宅平层商圈分梯队全景',
         fontsize=16, fontweight='bold', color=INK)
fig.text(0.03, 0.91,
         '15 平层商圈 · 三梯队 · 客群、价格段、产品类型差异显著 · "板块鄙视链" 是上海最独特的市场结构',
         fontsize=10.5, color='#666')

fig.text(0.03, 0.018,
         '数据来源: 丽兹行新房团队 27 场访谈 (2026.05) + 克而瑞月报 + 上海中原 + 上海规划资源局板块划分。价格段为 2025-2026 年代表项目区间，单价以官方网签备案为准。',
         fontsize=8, color='#808080', style='italic')
fig.text(0.03, 0.038,
         '注: 别墅板块 (西郊深度 + 浦东一江一山两国宾 + 佘山) 因决策逻辑与平层不同 (跨商圈横向比), 在第六章产品稀缺性中独立展开。',
         fontsize=8.5, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/14_上海商圈分梯队全景.png", dpi=200, facecolor='white')
print("saved 14_上海商圈分梯队全景 (v2)")
plt.close()

print("\n=== Phase 5 PNG v2 完成 ===")
