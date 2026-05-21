"""Phase 4 (Ch4 新房与土地) 三张静态 PNG - v2 修复版。
数据来源全部来自公开口径 / 三方机构。访谈材料仅作为方向性补充。
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from datetime import datetime

mpl.rcParams['font.sans-serif'] = ['PingFang HK', 'Heiti TC', 'Songti SC', 'Arial']
mpl.rcParams['axes.unicode_minus'] = False

OUT_DIR = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/图表"

ACCENT = '#1F3864'
HIGHLIGHT = '#C00000'
MUTED = '#A6A6A6'
INK = '#1a1a1a'


# ========================================
# 11 - 4.1 新房成交价格段结构 + 顶豪区域集中度 (2025)
# ========================================
fig = plt.figure(figsize=(13, 7.5))
gs = fig.add_gridspec(2, 2, width_ratios=[1.7, 1], height_ratios=[1, 0.85],
                       hspace=0.40, wspace=0.40,
                       left=0.12, right=0.96, top=0.78, bottom=0.10)

# 左：价格段 horizontal bar (跨两行)
ax1 = fig.add_subplot(gs[:, 0])

segments = ['1000 万以下\n(刚需 + 首改)', '1000-3000 万\n(基础改善)', '3000-5000 万\n(中段)', '5000 万+\n(顶豪)']
counts = [31368, 12000, 1006, 889]
shares = [69.3, 26.5, 2.2, 2.0]
yoys = [None, None, -43.8, 56.7]
colors = [MUTED, '#9DC3E6', HIGHLIGHT, ACCENT]

y_pos = np.arange(len(segments))[::-1]
bars = ax1.barh(y_pos, counts, color=colors, height=0.55,
                edgecolor='white', linewidth=1.5)

for i, (bar, c, s, yoy) in enumerate(zip(bars, counts, shares, yoys)):
    ax1.text(bar.get_width() + 600, bar.get_y() + bar.get_height()/2,
             f'{c:,} 套  ·  {s}%', va='center', ha='left',
             fontsize=11.5, color=INK, fontweight='bold')
    if yoy is not None:
        sign = '+' if yoy > 0 else ''
        clr = ACCENT if yoy > 0 else HIGHLIGHT
        ax1.text(bar.get_width() + 600, bar.get_y() + bar.get_height()/2 - 0.32,
                 f'同比 {sign}{yoy}%', va='center', ha='left',
                 fontsize=10, color=clr, fontweight='bold')

ax1.set_yticks(y_pos)
ax1.set_yticklabels(segments, fontsize=11, color=INK)
ax1.set_xlim(0, 40000)
ax1.set_xticks([0, 10000, 20000, 30000, 40000])
ax1.set_xticklabels(['0', '1 万', '2 万', '3 万', '4 万'], fontsize=9.5, color='#666')
ax1.set_xlabel('成交套数', fontsize=10, color='#666', labelpad=8)

for spine in ['top', 'right']:
    ax1.spines[spine].set_visible(False)
ax1.spines['left'].set_color('#d9d9d9')
ax1.spines['bottom'].set_color('#d9d9d9')
ax1.grid(axis='x', alpha=0.2, linestyle='--', color='#999')
ax1.set_axisbelow(True)

# 右上：5000万+ 区域分布饼图
ax2 = fig.add_subplot(gs[0, 1])
regions = ['黄浦  70%', '徐汇  13%', '浦东  8%', '其他  9%']
region_share = [70, 13, 8, 9]
region_colors = [ACCENT, '#5B7FA8', '#9DC3E6', MUTED]

wedges, texts = ax2.pie(region_share, labels=regions, colors=region_colors,
                        startangle=90, counterclock=False,
                        wedgeprops=dict(width=0.40, edgecolor='white', linewidth=2),
                        textprops=dict(fontsize=10, color=INK, fontweight='bold'),
                        labeldistance=1.18)

ax2.text(0, 0.10, '5000 万+', ha='center', va='center', fontsize=10, color='#666')
ax2.text(0, -0.12, '889 套', ha='center', va='center', fontsize=18,
         color=ACCENT, fontweight='bold')

# 右下：关键数据卡片
ax3 = fig.add_subplot(gs[1, 1])
ax3.axis('off')

cards = [
    ('45,263', '套 · 同比 -19%', '全年一手成交', HIGHLIGHT),
    ('81,337', '元/㎡ · 同比 +6.93%', '一手成交均价', ACCENT),
]
for i, (val, unit, label, color) in enumerate(cards):
    y_base = 0.85 - i * 0.50
    ax3.text(0.5, y_base, label, ha='center', fontsize=10, color='#666',
             transform=ax3.transAxes)
    ax3.text(0.5, y_base - 0.18, val, ha='center', fontsize=24,
             color=ACCENT, fontweight='bold', transform=ax3.transAxes)
    ax3.text(0.5, y_base - 0.36, unit, ha='center',
             fontsize=10.5, color=color, fontweight='bold', transform=ax3.transAxes)

# 主标题与副标题
fig.text(0.04, 0.94, '上海 2025 新房：量减 19% / 价升 7% 的"双轨"',
         fontsize=16, fontweight='bold', color=INK)
fig.text(0.04, 0.895,
         '5000 万+ 顶豪占全国 76% · 三区集中 91% · 中低段约 96% 但价由顶豪结构性拉升',
         fontsize=11, color='#666')
fig.text(0.04, 0.84,
         '左：全市一手房分价格段成交结构   ·   右：顶豪区域分布 + 全市量价指标',
         fontsize=9.5, color=MUTED, style='italic')
fig.text(0.04, 0.02,
         '数据来源: 上海中原、网上房地产 (2025 全年网签); 克而瑞 (1-11 月豪宅价格段; 占全国); 中指研究院',
         fontsize=8, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/11_上海新房价格段结构2025.png", dpi=200, facecolor='white')
print("saved 11_上海新房价格段结构2025")
plt.close()


# ========================================
# 12 - 4.2 上海土地市场关键变化时间轴 (2022-2026)
# ========================================
fig, ax = plt.subplots(figsize=(13, 6))
plt.subplots_adjust(left=0.04, right=0.97, top=0.78, bottom=0.13)

phases = [
    ('民企/本地房企主导', '2017-01-01', '2021-12-31', '#A9D18E'),
    ('央企集中进驻', '2022-01-01', '2024-08-31', '#9DC3E6'),
    ('限价松动+协议出让', '2024-09-01', '2025-12-31', ACCENT),
    ('供地放缓 / 精挑慢拍', '2026-01-01', '2026-12-31', HIGHLIGHT),
]

events = [
    ('2022-05-01', '2022.05', '招商进驻', '一年拿 4 地 / 入市 3 地'),
    ('2023-06-01', '2023 H1', '央企集中入沪', '越秀/华润/保利相继拿地'),
    ('2023-12-01', '2023.07', '海泰北外滩', '限价突破 17 万元/㎡'),
    ('2024-08-01', '2024.08', '长滩外滩', '销售备案 18-19 万元/㎡'),
    ('2025-03-01', '2025.03', '上海地产协议出让', '风貌产品归口'),
    ('2026-04-01', '2026.04', '黄浦核心区供地放缓', '一线访谈反馈'),
]

xmin = datetime(2021, 6, 1)
xmax = datetime(2027, 1, 1)

# 阶段带 (放在下半部分,避免与事件标签冲突)
for name, start, end, color in phases:
    s = datetime.fromisoformat(start)
    e = datetime.fromisoformat(end)
    ax.axvspan(s, e, ymin=0.18, ymax=0.34, color=color, alpha=0.60)
    mid = s + (e - s) / 2
    if (e - s).days > 200:
        ax.text(mid, 0.26, name, ha='center', va='center',
                fontsize=10, color='white', fontweight='bold',
                transform=ax.get_xaxis_transform())

# 主时间轴
ax.plot([xmin, xmax], [0.42, 0.42], color='#404040', linewidth=1.5, zorder=1,
        transform=ax.get_xaxis_transform())

# 事件点 (放在上半部分)
for date_str, date_label, title, desc in events:
    d = datetime.fromisoformat(date_str)
    ax.plot(d, 0.42, marker='o', markersize=10, color=HIGHLIGHT,
            markeredgecolor='white', markeredgewidth=2,
            transform=ax.get_xaxis_transform(), zorder=5)
    ax.plot([d, d], [0.42, 0.60], color='#999', linewidth=0.8, linestyle=':',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.85, title, ha='center', va='top',
            fontsize=10, color=INK, fontweight='bold',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.76, desc, ha='center', va='top',
            fontsize=8.8, color='#666',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.65, date_label, ha='center', va='top',
            fontsize=8.5, color=MUTED,
            transform=ax.get_xaxis_transform())

# 年份标签 (在阶段带下方)
for year in range(2022, 2027):
    d = datetime(year, 7, 1)
    ax.text(d, 0.08, str(year), ha='center', va='center',
            fontsize=11, color=INK, fontweight='bold',
            transform=ax.get_xaxis_transform())

# 年份分隔线
for year in range(2022, 2027):
    ax.axvline(datetime(year, 1, 1), color='#e8e8e8', linewidth=0.5, zorder=0)

ax.set_xlim(xmin, xmax)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xticks([])

for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

# 主标题与副标题
fig.text(0.04, 0.91, '上海土地市场关键变化时间轴 (2022-2026)',
         fontsize=15, fontweight='bold', color=ACCENT)
fig.text(0.04, 0.865,
         '央企主导 → 限价突破 → 协议出让 → 供地放缓 · 节奏与第二章政策周期同频',
         fontsize=10.5, color='#666')
fig.text(0.04, 0.02,
         '数据来源: 上海土地市场 (landshanghai.gov.cn) 出让公告; 克而瑞月报; 公开报道汇总。2026 部分判断含一线访谈。',
         fontsize=8, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/12_上海土地市场时间轴2022-2026.png", dpi=200, facecolor='white')
print("saved 12_上海土地市场时间轴2022-2026")
plt.close()


# ========================================
# 13 - 4.3 限售制度与解禁窗口时间轴 (2017-2029)
# ========================================
fig, ax = plt.subplots(figsize=(13, 6))
plt.subplots_adjust(left=0.04, right=0.97, top=0.78, bottom=0.13)

xmin = datetime(2016, 9, 1)
xmax = datetime(2029, 6, 1)

# 限售期阴影 (放在主轴下方，避免与节点冲突)
limit_start = datetime(2021, 2, 6)
limit_end = datetime(2026, 2, 6)
ax.axvspan(limit_start, limit_end, ymin=0.42, ymax=0.50, color=HIGHLIGHT, alpha=0.18)
ax.text(limit_start + (limit_end - limit_start) / 2, 0.46,
        '5 年限售期 (摇号项目)', ha='center', va='center',
        fontsize=9.5, color=HIGHLIGHT, fontweight='bold',
        transform=ax.get_xaxis_transform(), style='italic')

# 解禁窗口
release_start = datetime(2026, 2, 6)
release_end = datetime(2029, 4, 1)
ax.axvspan(release_start, release_end, ymin=0.42, ymax=0.50, color=ACCENT, alpha=0.18)
ax.text(release_start + (release_end - release_start) / 2, 0.46,
        '解禁窗口 (陆续到期)', ha='center', va='center',
        fontsize=9.5, color=ACCENT, fontweight='bold',
        transform=ax.get_xaxis_transform(), style='italic')

# 主时间轴
ax.plot([xmin, xmax], [0.38, 0.38], color='#404040', linewidth=1.5, zorder=1,
        transform=ax.get_xaxis_transform())

# 上方事件 (限售相关 - 红色)
upper_events = [
    ('2021-02-06', '沪十条', '积分摇号 + 5 年限售'),
    ('2026-02-26', '新沪七条\n+ 首批解禁开启', '2021 摇号项目陆续到期'),
    ('2027-09-01', '解禁高峰', '2022 摇号项目集中到期'),
]
for date_str, title, desc in upper_events:
    d = datetime.fromisoformat(date_str)
    ax.plot(d, 0.38, marker='o', markersize=11, color=HIGHLIGHT,
            markeredgecolor='white', markeredgewidth=2,
            transform=ax.get_xaxis_transform(), zorder=5)
    ax.plot([d, d], [0.38, 0.60], color='#999', linewidth=0.8, linestyle=':',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.90, title, ha='center', va='top',
            fontsize=10, color=HIGHLIGHT, fontweight='bold',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.76, desc, ha='center', va='top',
            fontsize=8.8, color='#666',
            transform=ax.get_xaxis_transform())

# 下方事件 (限价/松绑相关 - 蓝色)
lower_events = [
    ('2017-03-01', '限价启动', '新房备案价指导制度'),
    ('2023-07-01', '海泰突破', '核心区限价松动'),
    ('2024-11-01', '取消普宅', '税负+限价双松绑'),
]
for date_str, title, desc in lower_events:
    d = datetime.fromisoformat(date_str)
    ax.plot(d, 0.38, marker='o', markersize=11, color=ACCENT,
            markeredgecolor='white', markeredgewidth=2,
            transform=ax.get_xaxis_transform(), zorder=5)
    ax.plot([d, d], [0.38, 0.20], color='#999', linewidth=0.8, linestyle=':',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.14, title, ha='center', va='top',
            fontsize=10, color=ACCENT, fontweight='bold',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.02, desc, ha='center', va='top',
            fontsize=8.8, color='#666',
            transform=ax.get_xaxis_transform())

# 年份刻度
year_ticks = [2017, 2019, 2021, 2023, 2025, 2027, 2029]
for year in year_ticks:
    d = datetime(year, 1, 1)
    ax.plot(d, 0.38, marker='|', markersize=12, color='#404040',
            transform=ax.get_xaxis_transform())
    ax.text(d, 0.32, str(year), ha='center', va='top',
            fontsize=9, color=MUTED,
            transform=ax.get_xaxis_transform())

ax.set_xlim(xmin, xmax)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xticks([])

for spine in ['top', 'right', 'left', 'bottom']:
    ax.spines[spine].set_visible(False)

# 主标题与副标题
fig.text(0.04, 0.91, '上海限售制度与解禁窗口 (2017-2029)',
         fontsize=15, fontweight='bold', color=ACCENT)
fig.text(0.04, 0.865,
         '2021.02 沪十条 + 积分摇号 + 5 年限售 → 2026.02 起首批解禁 → 2027-2028 进入高峰',
         fontsize=10.5, color='#666')
fig.text(0.04, 0.02,
         '数据来源: 上海市住建委政策文件 (沪府办、沪建市场) 历年发布; 限售年限以"沪十条"配套文件为准。具体解禁套数需结合各摇号项目网签备案推算。',
         fontsize=8, color='#808080', style='italic')

plt.savefig(f"{OUT_DIR}/13_上海限售解禁时间轴.png", dpi=200, facecolor='white')
print("saved 13_上海限售解禁时间轴")
plt.close()

print("\n=== Phase 4 PNG v2 全部生成完毕 ===")
