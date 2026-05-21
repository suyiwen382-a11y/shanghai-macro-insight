"""Phase 3 五张静态 PNG 备份 - 与 HTML 中 ECharts 图表数据一致。"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

mpl.rcParams['font.sans-serif'] = ['PingFang HK', 'Heiti TC', 'Songti SC', 'Arial']
mpl.rcParams['axes.unicode_minus'] = False

OUT_DIR = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/图表"


# ========== 06 价格长周期 ==========
fig, ax = plt.subplots(figsize=(12, 6))
years = ["2003", "2005", "2007", "2008", "2010", "2012", "2014", "2015", "2016", "2018", "2020", "2021", "2022", "2023", "2024", "2025"]
prices = [5500, 7400, 11000, 12500, 22000, 25000, 30000, 32000, 45000, 49000, 55000, 64000, 66000, 56000, 50000, 45000]

ax.fill_between(range(len(years)), prices, alpha=0.18, color='#1F3864')
ax.plot(range(len(years)), prices, color='#1F3864', linewidth=2.5, marker='o', markersize=6)

# 高点标注
peak_idx = prices.index(66000)
ax.annotate('高点 6.6 万 (2022)', xy=(peak_idx, 66000), xytext=(peak_idx-3, 70000),
            fontsize=10, color='#C00000', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='#C00000', lw=1.2))

# 下行区域阴影
ax.axvspan(peak_idx, len(years)-1, alpha=0.05, color='#C00000')
ax.text(peak_idx + (len(years) - peak_idx)/2, 8000, '下行调整期\n累计 -32% (33 个月)',
        ha='center', va='center', fontsize=10, color='#C00000', alpha=0.7)

ax.set_xticks(range(len(years)))
ax.set_xticklabels(years, fontsize=9, color='#666')
ax.set_yticks(range(0, 75001, 10000))
ax.set_yticklabels([f'{v//10000} 万' for v in range(0, 75001, 10000)], fontsize=10, color='#666')
ax.set_ylim(0, 75000)
ax.set_ylabel('元/㎡ (综合口径)', fontsize=10, color='#666')

for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)
ax.spines['left'].set_color('#d9d9d9')
ax.spines['bottom'].set_color('#d9d9d9')
ax.grid(axis='y', alpha=0.2, linestyle='--', color='#999')
ax.set_axisbelow(True)

ax.set_title('上海二手房均价长周期 (2003-2025)',
             fontsize=14, fontweight='bold', color='#1F3864', loc='left', pad=18)
fig.text(0.06, 0.92, '综合口径 · 元/㎡ · 二十年涨约 12 倍 · 2022 年见顶后下行 33 个月',
         fontsize=10.5, color='#666')
fig.text(0.06, 0.02,
         '数据来源: 上海统计年鉴、中指研究院、易居研究院、链家/贝壳、国家统计局 70 城综合推算 (方向性参考)',
         fontsize=8, color='#808080', style='italic')

plt.tight_layout(rect=[0, 0.04, 1, 0.91])
plt.savefig(f"{OUT_DIR}/06_上海二手房均价长周期.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved 06_上海二手房均价长周期")
plt.close()


# ========== 07 月度成交量 ==========
fig, ax1 = plt.subplots(figsize=(12, 5.5))
months = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
secondHand = [18500, 14200, 29345, 23416, 21100, 19800, 19500, 20100, 20800, 19600, 22943, 23000]
newHome = [3200, 2800, 4500, 4200, 3900, 4100, 3850, 3700, 4000, 3700, 3500, 3800]

x = np.arange(len(months))
ax1.bar(x, secondHand, color='#1F3864', alpha=0.85, label='二手房 (左)', width=0.65)
ax1.set_ylabel('二手房成交 (套)', color='#1F3864', fontsize=10)
ax1.tick_params(axis='y', labelcolor='#1F3864', labelsize=10)
ax1.set_xticks(x)
ax1.set_xticklabels(months, fontsize=10, color='#404040')

for i, v in enumerate(secondHand):
    ax1.text(i, v + 600, f'{v//1000:.0f}k', ha='center', fontsize=8.5, color='#1F3864')

ax2 = ax1.twinx()
ax2.plot(x, newHome, color='#C00000', linewidth=2, marker='o', markersize=6, label='新房 (右)')
ax2.set_ylabel('新房成交 (套)', color='#C00000', fontsize=10)
ax2.tick_params(axis='y', labelcolor='#C00000', labelsize=10)
ax2.set_ylim(0, 6000)

for spine_name, spine in ax1.spines.items():
    if spine_name in ['top', 'right']:
        spine.set_visible(False)
    else:
        spine.set_color('#d9d9d9')
ax2.spines['top'].set_visible(False)

ax1.grid(axis='y', alpha=0.2, linestyle='--', color='#999')
ax1.set_axisbelow(True)

ax1.set_title('上海一二手房月度成交量 (2025)',
              fontsize=14, fontweight='bold', color='#1F3864', loc='left', pad=18)
fig.text(0.06, 0.92, '二手房 3 月达年度高峰 29345 套；11-12 月翘尾连续突破 2.3 万套',
         fontsize=10.5, color='#666')
fig.text(0.06, 0.02, '数据来源: 上海中原、上海链家月度网签数据',
         fontsize=8, color='#808080', style='italic')

ax1.legend(loc='upper right', frameon=False, fontsize=10, labelcolor='#1F3864')
ax2.legend(loc='upper right', bbox_to_anchor=(1, 0.92), frameon=False, fontsize=10, labelcolor='#C00000')

plt.tight_layout(rect=[0, 0.04, 1, 0.91])
plt.savefig(f"{OUT_DIR}/07_上海一二手月度成交量2025.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved 07_上海一二手月度成交量2025")
plt.close()


# ========== 08 价格段同比 ==========
fig, ax = plt.subplots(figsize=(11, 4.5))
segments = ["5000 万+ (顶豪)", "3000-5000 万", "1000-3000 万"]
yoys = [56.7, -43.8, 0]
colors = ['#1F3864', '#C00000', '#A6A6A6']

bars = ax.barh(segments[::-1], yoys[::-1], color=colors[::-1], height=0.5, edgecolor='white', linewidth=1)
for bar, v in zip(bars, yoys[::-1]):
    sign = '+' if v > 0 else ''
    ax.text(bar.get_width() + (1.5 if v >= 0 else -1.5),
            bar.get_y() + bar.get_height()/2,
            f'{sign}{v}%',
            va='center', ha='left' if v >= 0 else 'right',
            fontsize=12, color='#404040', fontweight='bold')

ax.axvline(0, color='#666', linewidth=0.8)
ax.set_xlim(-55, 75)
ax.set_xlabel('同比 %', fontsize=10, color='#666')
ax.tick_params(axis='x', labelsize=10, colors='#666')
ax.tick_params(axis='y', labelsize=11, colors='#404040')
for spine_name in ['top', 'right', 'left']:
    ax.spines[spine_name].set_visible(False)
ax.spines['bottom'].set_color('#d9d9d9')
ax.grid(axis='x', alpha=0.2, linestyle='--', color='#999')
ax.set_axisbelow(True)

ax.set_title('上海新房豪宅分价格段成交同比 (2025)',
             fontsize=14, fontweight='bold', color='#1F3864', loc='left', pad=18)
fig.text(0.06, 0.92, '5000 万+ 顶豪 +56.7% (独立行情) · 3000-5000 万段 -43.8% (供应转移)',
         fontsize=10.5, color='#666')
fig.text(0.06, 0.02, '数据来源: 克而瑞、中指研究院、上海链家豪宅团队、各项目网签数据 (同比基数 2024)',
         fontsize=8, color='#808080', style='italic')

plt.tight_layout(rect=[0, 0.05, 1, 0.91])
plt.savefig(f"{OUT_DIR}/08_上海豪宅分价格段同比2025.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved 08_上海豪宅分价格段同比2025")
plt.close()


# ========== 09 挂牌量与议价 ==========
fig, ax1 = plt.subplots(figsize=(12, 5))
quarters = ["2023Q1", "2023Q2", "2023Q3", "2023Q4", "2024Q1", "2024Q2", "2024Q3", "2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1"]
listVol = [8.5, 10.2, 12.5, 14.8, 16.5, 17.8, 18.0, 17.5, 16.8, 15.5, 14.2, 13.0, 12.5]
bargain = [6, 7, 8, 9, 10, 11, 11, 10, 9, 7, 6, 4, 3.5]

x = np.arange(len(quarters))
ax1.fill_between(x, listVol, alpha=0.2, color='#1F3864')
ax1.plot(x, listVol, color='#1F3864', linewidth=2.5, marker='o', markersize=6, label='挂牌量 (左, 万套)')
ax1.set_ylabel('挂牌量 (万套)', color='#1F3864', fontsize=10)
ax1.tick_params(axis='y', labelcolor='#1F3864', labelsize=10)
ax1.set_xticks(x)
ax1.set_xticklabels(quarters, rotation=30, fontsize=9, color='#404040')
ax1.set_ylim(0, 20)

ax2 = ax1.twinx()
ax2.plot(x, bargain, color='#C00000', linewidth=2.5, marker='D', markersize=6,
         linestyle='--', label='议价空间 (右, %)')
ax2.set_ylabel('议价空间 (%)', color='#C00000', fontsize=10)
ax2.tick_params(axis='y', labelcolor='#C00000', labelsize=10)
ax2.set_ylim(0, 15)

for spine_name in ['top']:
    ax1.spines[spine_name].set_visible(False)
    ax2.spines[spine_name].set_visible(False)
ax1.spines['left'].set_color('#d9d9d9')
ax1.spines['bottom'].set_color('#d9d9d9')
ax2.spines['right'].set_color('#d9d9d9')
ax1.grid(axis='y', alpha=0.2, linestyle='--', color='#999')
ax1.set_axisbelow(True)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', frameon=False, fontsize=10)

ax1.set_title('上海二手房挂牌量与议价空间 (2023-2026)',
              fontsize=14, fontweight='bold', color='#1F3864', loc='left', pad=18)
fig.text(0.06, 0.92, '挂牌量从 18 万套峰值回落至 12.5 万套 · 议价空间从 11% 收窄至 3.5%',
         fontsize=10.5, color='#666')
fig.text(0.06, 0.02,
         '数据来源: 上海链家、贝壳研究院、克而瑞 2023-2026 月度跟踪 (议价空间数据综合一线门店访谈+平台公开)',
         fontsize=8, color='#808080', style='italic')

plt.tight_layout(rect=[0, 0.06, 1, 0.91])
plt.savefig(f"{OUT_DIR}/09_上海二手挂牌量议价空间.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved 09_上海二手挂牌量议价空间")
plt.close()


# ========== 10 各区新房均价同比 ==========
fig, ax = plt.subplots(figsize=(11, 5.5))
areas = ["浦东核心区", "徐汇", "黄浦", "静安", "长宁", "杨浦/虹口", "中环外", "外环外 (近郊)", "远郊"]
yoys = [22, 12, 6, 4, 2, 0, -3, -8, -15]
colors = []
for v in yoys:
    if v >= 6:
        colors.append('#1F3864')
    elif v >= 0:
        colors.append('#9DC3E6')
    elif v >= -8:
        colors.append('#E6B8B8')
    else:
        colors.append('#C00000')

bars = ax.barh(areas[::-1], yoys[::-1], color=colors[::-1], height=0.55, edgecolor='white', linewidth=1)
for bar, v in zip(bars, yoys[::-1]):
    sign = '+' if v > 0 else ''
    ax.text(bar.get_width() + (0.5 if v >= 0 else -0.5),
            bar.get_y() + bar.get_height()/2,
            f'{sign}{v}%',
            va='center', ha='left' if v >= 0 else 'right',
            fontsize=10.5, color='#404040', fontweight='bold')

ax.axvline(0, color='#666', linewidth=0.8)
ax.set_xlim(-22, 28)
ax.set_xlabel('同比 %', fontsize=10, color='#666')
ax.tick_params(axis='x', labelsize=10, colors='#666')
ax.tick_params(axis='y', labelsize=11, colors='#404040')
for spine_name in ['top', 'right', 'left']:
    ax.spines[spine_name].set_visible(False)
ax.spines['bottom'].set_color('#d9d9d9')
ax.grid(axis='x', alpha=0.2, linestyle='--', color='#999')
ax.set_axisbelow(True)

ax.set_title('上海 2025 年新房均价同比变化 (核心区 vs 外环)',
             fontsize=14, fontweight='bold', color='#1F3864', loc='left', pad=18)
fig.text(0.06, 0.92, '浦东 +22% · 徐汇 +12% · 黄浦 +6% · 郊区下行',
         fontsize=10.5, color='#666')
fig.text(0.06, 0.02, '数据来源: 上海中原、上海链家、克而瑞各区数据 (2025 上半年新房成交均价同比 2024)',
         fontsize=8, color='#808080', style='italic')

plt.tight_layout(rect=[0, 0.04, 1, 0.91])
plt.savefig(f"{OUT_DIR}/10_上海各区新房均价同比2025.png", dpi=200, bbox_inches='tight', facecolor='white')
print("saved 10_上海各区新房均价同比2025")
plt.close()


print("\n所有 Phase 3 静态 PNG 备份生成完成。")
