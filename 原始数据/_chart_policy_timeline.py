"""政策时间轴静态 PNG 备份 (v3 - 改进标签布局)。"""
import matplotlib.pyplot as plt
import matplotlib as mpl
from datetime import date
import matplotlib.dates as mdates

mpl.rcParams['font.sans-serif'] = ['PingFang HK', 'Heiti TC', 'Songti SC', 'Arial']
mpl.rcParams['axes.unicode_minus'] = False

OUT = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/图表/05_政策时间轴2003-2026.png"

phases = [
    {"name": "阶段一 · 早期调控", "start": date(2003, 6, 1), "end": date(2011, 1, 30), "color": "#A9D18E", "desc": "国八条·国十条·全国性调控"},
    {"name": "阶段二 · 限购+房产税", "start": date(2011, 1, 31), "end": date(2016, 2, 29), "color": "#9DC3E6", "desc": "限购令落地+沪渝房产税试点"},
    {"name": "阶段三 · 限价倒挂期", "start": date(2016, 3, 1), "end": date(2024, 9, 28), "color": "#C00000", "desc": "限价+积分摇号+打新红利"},
    {"name": "阶段四 · 全面松绑", "start": date(2024, 9, 29), "end": date(2026, 4, 30), "color": "#1F3864", "desc": "信贷+税收+公积金组合工具"},
]

# 事件：放在时间轴下方，按时间顺序错开高度
events = [
    (date(2005, 3, 26), "国八条", "全国性调控"),
    (date(2010, 4, 15), "国十条", "首次限购+限贷"),
    (date(2011, 1, 28), "房产税试点", "沪渝首批"),
    (date(2016, 3, 25), "沪九条", "限购升级"),
    (date(2017, 3, 1), "限价启动", "备案价指导"),
    (date(2021, 2, 6), "积分摇号", "沪十条"),
    (date(2023, 7, 1), "海泰突破", "限价被突破"),
    (date(2024, 9, 29), "沪七条", "外环外松绑"),
    (date(2024, 12, 1), "取消普宅", "豪宅税负降"),
    (date(2025, 8, 25), "沪六条", "外环外不限套"),
    (date(2026, 2, 26), "新沪七条", "外环内 3→1 年"),
]

fig, ax = plt.subplots(figsize=(15, 7.5))

# Phase bands (top half)
BAR_HEIGHT = 0.5
PHASE_Y = 5  # all phases at the same vertical position
for p in phases:
    duration = (p["end"] - p["start"]).days
    ax.barh(PHASE_Y, duration, left=p["start"], height=BAR_HEIGHT,
            color=p["color"], edgecolor='white', linewidth=1.2, alpha=0.92)
    # phase name (above band)
    midpoint = p["start"] + (p["end"] - p["start"]) / 2
    ax.text(midpoint, PHASE_Y + 0.55, p["name"], ha='center', va='bottom',
            fontsize=11, color=p["color"], fontweight='bold')
    # phase desc (inside band)
    ax.text(midpoint, PHASE_Y, p["desc"], ha='center', va='center',
            fontsize=9.5, color='white', fontweight='bold')

# Time axis line
ax.axhline(y=3.5, color='#bfbfbf', linewidth=0.8, zorder=1)

# Events: alternating layers below time axis
LAYER_HEIGHTS = [2.7, 1.6, 2.7, 1.6, 2.7, 1.6, 2.7, 2.7, 1.6, 2.7, 1.6]  # custom per-event y
for i, (d, label, sub) in enumerate(events):
    y = LAYER_HEIGHTS[i]
    # Marker on time axis
    ax.scatter([d], [3.5], marker='o', s=70, color='#C00000', zorder=5,
               edgecolor='white', linewidth=1.5)
    # Vertical line to label
    ax.plot([d, d], [3.5, y + 0.35], color='#cccccc', linewidth=0.8, zorder=2)
    # Label box
    ax.text(d, y, f'{label}\n{sub}\n{d.strftime("%Y.%m")}',
            ha='center', va='center', fontsize=8.5, color='#1a1a1a',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='white',
                      edgecolor='#C00000', linewidth=0.8))

# Axes
ax.set_ylim(0.4, 6.5)
ax.set_xlim(date(2003, 1, 1), date(2027, 1, 1))
ax.set_yticks([])
ax.xaxis.set_major_locator(mdates.YearLocator(2))
ax.xaxis.set_minor_locator(mdates.YearLocator(1))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
ax.tick_params(axis='x', colors='#666', labelsize=10, length=4)

for spine in ['top', 'right', 'left']:
    ax.spines[spine].set_visible(False)
ax.spines['bottom'].set_color('#d9d9d9')
ax.grid(axis='x', alpha=0.15, linestyle='--', color='#999', which='major')
ax.set_axisbelow(True)

# Title & subtitle
ax.set_title('上海楼市政策周期时间轴 (2003-2026)',
             fontsize=15.5, fontweight='bold', color='#1F3864', loc='left', pad=22)
fig.text(0.06, 0.93,
         '从早期调控 → 限购+房产税 → 限价倒挂 → 全面松绑 · 共 4 个阶段，11 个关键政策节点',
         fontsize=11, color='#666')

fig.text(0.06, 0.02,
         '数据来源: 上海市住建委、房屋管理局、规划资源局历年政策文件; 新华社、上海证券报、中房网等公开报道汇总',
         fontsize=8, color='#808080', style='italic')

plt.tight_layout(rect=[0, 0.04, 1, 0.91])
plt.savefig(OUT, dpi=200, bbox_inches='tight', facecolor='white')
print(f"saved → {OUT}")
