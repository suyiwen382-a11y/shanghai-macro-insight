"""Chart 01: GFCI 39 Top 15 - Shanghai highlighted in red."""
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams['font.sans-serif'] = ['PingFang HK', 'Heiti TC', 'Songti SC', 'Arial']
mpl.rcParams['axes.unicode_minus'] = False

OUT = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/图表/01_GFCI39_全球金融中心Top15.png"

# GFCI 39 (March 2026) data
data = [
    ("1. 纽约 New York", 767, "USA"),
    ("2. 伦敦 London", 766, "UK"),
    ("3. 香港 Hong Kong", 765, "CHN"),
    ("4. 新加坡 Singapore", 764, "SGP"),
    ("5. 旧金山 San Francisco", 744, "USA"),
    ("6. 上海 Shanghai", 743, "CHN-SH"),
    ("7. 迪拜 Dubai", 742, "UAE"),
    ("8. 首尔 Seoul", 741, "KOR"),
    ("9. 深圳 Shenzhen", 740, "CHN"),
    ("10. 东京 Tokyo", 739, "JPN"),
    ("11. 苏黎世 Zurich", 738, "CHE"),
    ("12. 洛杉矶 Los Angeles", 737, "USA"),
    ("13. 波士顿 Boston", 736, "USA"),
    ("14. 芝加哥 Chicago", 735, "USA"),
    ("15. 法兰克福 Frankfurt", 734, "DEU"),
]

labels = [d[0] for d in data]
scores = [d[1] for d in data]
colors = ['#C00000' if d[2] == 'CHN-SH' else ('#1F3864' if d[2].startswith('CHN') else '#A6A6A6') for d in data]

fig, ax = plt.subplots(figsize=(11, 7.5))
bars = ax.barh(labels[::-1], scores[::-1], color=colors[::-1], edgecolor='white', linewidth=0.5)

# Annotate scores
for bar, score in zip(bars, scores[::-1]):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
            str(score), va='center', fontsize=10, color='#404040')

# Highlight Shanghai annotation
ax.annotate('上海首次进入全球前 6\n较上期 GFCI 38 上升 2 位',
            xy=(743, 9), xytext=(700, 11),
            fontsize=11, color='#C00000', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='#C00000', lw=1.5),
            ha='center')

ax.set_xlim(720, 775)
ax.set_xlabel('GFCI 综合竞争力评分', fontsize=11, color='#404040')
ax.set_title('上海首次跻身全球金融中心 Top 6\nGFCI 39 全球金融中心指数 (2026 年 3 月)',
             fontsize=14, fontweight='bold', color='#1F3864', pad=15, loc='left')

# Source & note
fig.text(0.06, 0.02,
         '数据来源: Z/Yen + 中国(深圳)综合开发研究院 GFCI 39 (2026.03.26)；红色为上海，深蓝为其他中国城市',
         fontsize=8, color='#808080', style='italic')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#D9D9D9')
ax.spines['bottom'].set_color('#D9D9D9')
ax.tick_params(colors='#404040', length=0)
ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)

plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig(OUT, dpi=200, bbox_inches='tight', facecolor='white')
print(f"saved → {OUT}")
