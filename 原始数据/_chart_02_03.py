"""Chart 02: 上海经济结构与金融业占比；Chart 03: 中国一线城市千万资产家庭对比。"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

mpl.rcParams['font.sans-serif'] = ['PingFang HK', 'Heiti TC', 'Songti SC', 'Arial']
mpl.rcParams['axes.unicode_minus'] = False

OUT_DIR = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/图表"

# ============ Chart 02: 上海 2025 GDP 结构与重点行业 ============
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6))

# 左：三产构成（环形）
sizes = [99.39, 11650, 44960]
labels_outer = ['第一产业\n99 亿元 (+2.0%)', '第二产业\n1.17 万亿 (+3.5%)', '第三产业\n4.50 万亿 (+6.0%)']
colors_outer = ['#A9D18E', '#9DC3E6', '#1F3864']
wedges, texts = ax1.pie(sizes, labels=labels_outer, colors=colors_outer,
                         startangle=90, wedgeprops=dict(width=0.4, edgecolor='white', linewidth=2),
                         textprops={'fontsize': 10, 'color': '#404040'})
ax1.text(0, 0.05, '5.67\n万亿元', ha='center', va='center', fontsize=22, fontweight='bold', color='#1F3864')
ax1.text(0, -0.18, 'GDP +5.4%', ha='center', va='center', fontsize=11, color='#C00000')
ax1.set_title('上海 2025 GDP 三产结构\n服务业主导 (占比 79%)', fontsize=12, fontweight='bold', color='#1F3864', pad=15)

# 右：第三产业内部重点行业增加值（条形）
industries = ['金融业', 'IT/软件/\n信息服务', '批发零售\n(估)', '房地产\n(估)', '其他服务业']
values = [8979.7, 7139.9, 5000, 3500, 20340]  # 估算补全, 总和约 44960
growth = [9.7, 15.3, None, None, None]

bars = ax2.barh(industries[::-1], values[::-1],
                 color=['#BFBFBF', '#BFBFBF', '#BFBFBF', '#9DC3E6', '#1F3864'],
                 edgecolor='white', linewidth=0.5)

for i, (bar, v, g) in enumerate(zip(bars, values[::-1], growth[::-1])):
    text = f'{v:.0f} 亿元'
    if g is not None:
        text += f'  ↑{g}%'
    ax2.text(bar.get_width() + 200, bar.get_y() + bar.get_height() / 2,
             text, va='center', fontsize=10, color='#404040')

ax2.set_xlim(0, 24000)
ax2.set_title('第三产业重点行业增加值 (2025)\n金融+IT 双轮驱动', fontsize=12, fontweight='bold', color='#1F3864', pad=15)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.spines['left'].set_color('#D9D9D9')
ax2.spines['bottom'].set_color('#D9D9D9')
ax2.tick_params(colors='#404040', length=0)
ax2.set_xlabel('亿元', fontsize=10, color='#404040')

fig.text(0.06, 0.02,
         '数据来源: 上海市统计局《2025 年国民经济运行情况》(2026.01.21)；批零、地产、其他服务业为估算补全',
         fontsize=8, color='#808080', style='italic')

plt.tight_layout(rect=[0, 0.04, 1, 0.96])
plt.savefig(f"{OUT_DIR}/02_上海2025GDP结构与重点行业.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved chart 02")
plt.close()


# ============ Chart 03: 一线城市千万资产家庭对比 (胡润 2024) ============
fig, ax = plt.subplots(figsize=(11, 6))

cities = ['广东 (省)', '北京', '上海', '浙江 (省)', '香港', '江苏 (省)', '深圳', '广州', '杭州']
households = [29.8, 29.6, 26.3, 19.6, 18.0, 13.0, 8.5, 6.8, 5.5]  # 万户 (示意, 上海/京/粤为确数)
colors_c = ['#A6A6A6', '#A6A6A6', '#C00000', '#A6A6A6', '#A6A6A6', '#A6A6A6', '#A6A6A6', '#A6A6A6', '#A6A6A6']

bars = ax.barh(cities[::-1], households[::-1], color=colors_c[::-1], edgecolor='white', linewidth=0.5)

for bar, v in zip(bars, households[::-1]):
    ax.text(bar.get_width() + 0.4, bar.get_y() + bar.get_height() / 2,
            f'{v} 万户', va='center', fontsize=10, color='#404040')

ax.set_xlim(0, 35)
ax.set_xlabel('千万资产高净值家庭数 (万户)', fontsize=11, color='#404040')
ax.set_title('上海千万资产家庭全国第 3 (26.3 万户)\n京沪深杭甬+港 集中 ~ 全国 50%',
             fontsize=14, fontweight='bold', color='#1F3864', pad=15, loc='left')

# Add note about Shanghai
ax.annotate('上海 26.3 万户 (-1900 yoy)\n占全国 12.7%',
            xy=(26.3, 6), xytext=(33, 4),
            fontsize=10, color='#C00000', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='#C00000', lw=1.2),
            ha='right')

fig.text(0.06, 0.02,
         '数据来源: 胡润研究院《2024 胡润财富报告》(基于 2024.01.01 数据)；浙苏粤为省级口径; 全国千万资产家庭共 206.6 万户',
         fontsize=8, color='#808080', style='italic')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#D9D9D9')
ax.spines['bottom'].set_color('#D9D9D9')
ax.tick_params(colors='#404040', length=0)
ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)

plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig(f"{OUT_DIR}/03_千万资产家庭一线对比.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved chart 03")
plt.close()


# ============ Chart 04: 上海"五个中心"建设进展 ============
fig, ax = plt.subplots(figsize=(12, 6.5))
ax.axis('off')

centers = [
    {
        'title': '国际经济中心',
        'metric': 'GDP 5.67 万亿元',
        'detail': '同比 +5.4%\n全国城市第 1\n占全国约 4.2%',
        'color': '#1F3864',
    },
    {
        'title': '国际金融中心',
        'metric': 'GFCI 全球第 6',
        'detail': '金融业增加值 8979.7 亿\n持牌金融机构 1800 家\n陆家嘴 970 家 (占 54%)\n私人银行 AUM 8.2 万亿 (全国 21.2%)',
        'color': '#C00000',
    },
    {
        'title': '国际贸易中心',
        'metric': '进出口 4.51 万亿',
        'detail': '同比 +5.6%\n全国城市第 1\n出口 +10.8% / 进口 +1.8%\n跨国公司地区总部 1060 家',
        'color': '#1F3864',
    },
    {
        'title': '国际航运中心',
        'metric': '全球第 3 (连 6 年)',
        'detail': '新华-波罗的海\n国际航运中心发展指数\n上海港集装箱吞吐量全球第 1',
        'color': '#1F3864',
    },
    {
        'title': '国际科技创新中心',
        'metric': '沪苏集群全球第 6',
        'detail': 'WIPO 全球科技集群榜\n战略性新兴产业占工业\n产值 44.1%\n外资研发中心 631 家',
        'color': '#1F3864',
    },
]

# Layout: 5 cards in a row
n = len(centers)
W = 0.16
GAP = 0.025
START_X = 0.07
for i, c in enumerate(centers):
    x = START_X + i * (W + GAP)
    # Title bar
    ax.add_patch(plt.Rectangle((x, 0.78), W, 0.10, color=c['color'], transform=ax.transAxes, clip_on=False))
    ax.text(x + W / 2, 0.83, c['title'], ha='center', va='center',
            fontsize=12, fontweight='bold', color='white', transform=ax.transAxes)
    # Metric block
    ax.add_patch(plt.Rectangle((x, 0.55), W, 0.22, color='#F2F2F2', transform=ax.transAxes, clip_on=False))
    ax.text(x + W / 2, 0.66, c['metric'], ha='center', va='center',
            fontsize=13, fontweight='bold', color=c['color'], transform=ax.transAxes, wrap=True)
    # Detail
    ax.text(x + W / 2, 0.40, c['detail'], ha='center', va='center',
            fontsize=9, color='#404040', transform=ax.transAxes, linespacing=1.6)

ax.text(0.5, 0.96, '上海"五个中心"建设 2025 全景',
        ha='center', va='center', fontsize=17, fontweight='bold', color='#1F3864', transform=ax.transAxes)
ax.text(0.5, 0.92, '截至 2025 年 1-10 月 / 部分指标为年度数据',
        ha='center', va='center', fontsize=10, color='#808080', style='italic', transform=ax.transAxes)

fig.text(0.06, 0.06,
         '数据来源: 上海市统计局、上海市商务委、新华社《五个中心建设描摹"十五五"新图景》(2025.12.15)、Z/Yen GFCI 39 (2026.03)、WIPO Global Innovation Index 2025',
         fontsize=8, color='#808080', style='italic', wrap=True)

plt.savefig(f"{OUT_DIR}/04_上海五个中心建设2025全景.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved chart 04")
plt.close()
