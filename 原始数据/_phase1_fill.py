"""
Phase 1 data ingestion: 国际地位 + 国内地位 + 人口 + 财富盘 (initial).
All values cite open sources with retrieval dates.
"""
import datetime
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

XLSX = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/上海宏观数据底稿.xlsx"
TODAY = "2026-05-13"

wb = load_workbook(XLSX)

BODY_FONT = Font(name="PingFang SC", size=10)
ALT_FILL = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
THIN = Side(border_style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def fill_rows(ws, rows, start_row=2):
    for i, row in enumerate(rows):
        r = start_row + i
        for j, val in enumerate(row, 1):
            c = ws.cell(row=r, column=j, value=val)
            c.font = BODY_FONT
            c.border = BORDER
            c.alignment = LEFT if isinstance(val, str) and len(str(val)) > 6 else CENTER
            if i % 2 == 1:
                c.fill = ALT_FILL
        ws.row_dimensions[r].height = 28


# ===================== 01 国际地位 =====================
ws = wb["01_国际地位"]
# Headers: 指数名称, 发布机构, 最新一期, 上海排名, 全球总样本, 上一期排名, 变化, 口径, 来源URL, 抓取日期
rows_01 = [
    ["GFCI 全球金融中心指数", "Z/Yen Group + 中国(深圳)综合开发研究院", "GFCI 39 (2026.03)", "第 6 名", "120", "第 8 名", "↑2", "整体竞争力评分 743", "https://www.longfinance.net/programmes/financial-centre-futures/global-financial-centres-index/", TODAY],
    ["GFCI 全球金融中心指数·参考·香港", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 3 名", "120", "—", "—", "评分 765", "同上", TODAY],
    ["GFCI 全球金融中心指数·参考·深圳", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 9 名", "120", "—", "—", "评分 740", "同上", TODAY],
    ["GFCI·参考·新加坡", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 4 名", "120", "—", "—", "评分 764", "同上", TODAY],
    ["GFCI·参考·东京", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 10 名", "120", "—", "进入前 10", "评分 739", "同上", TODAY],
    ["GaWC 世界城市等级", "拉夫堡大学 GaWC", "GaWC 2024 (2024.10.25)", "Alpha+", "300+", "Alpha+", "持平", "中国 Alpha+ 仅 3 城: 港/京/沪", "https://gawc.lboro.ac.uk/gawc-worlds/the-world-according-to-gawc/world-cities-2024/", TODAY],
    ["Knight Frank Prime Global Cities Index", "Knight Frank", "Q3 2025", "待补单点", "46", "—", "—", "豪宅价格指数, 46 城样本", "https://www.knightfrank.com/research/report-library/prime-global-cities-index-q3-2025-12571.aspx", TODAY],
    ["Hurun Global Wealth Migration Report", "Hurun + Henley", "2025", "—", "—", "—", "—", "高净值迁徙数据", "https://www.hurun.net", TODAY],
]
fill_rows(ws, rows_01)

# ===================== 02 国内地位 =====================
ws = wb["02_国内地位"]
# Headers: 年份, 指标, 上海数值, 单位, 全国占比%, 排名, 同比%, 口径, 来源, 抓取日期
rows_02 = [
    [2025, "地区生产总值 GDP", 56708.71, "亿元", "约 4.2%", "全国城市第 1", 5.4, "按不变价格计算", "上海统计局《2025国民经济运行情况》", TODAY],
    [2025, "人均 GDP (估算)", 22.82, "万元/人", "—", "—", "—", "GDP/常住人口", "上海统计局 (计算)", TODAY],
    [2025, "第一产业增加值", 99.39, "亿元", "—", "—", 2.0, "—", "同上", TODAY],
    [2025, "第二产业增加值", 11650, "亿元", "—", "—", 3.5, "—", "同上", TODAY],
    [2025, "第三产业增加值", 44960, "亿元", "—", "—", 6.0, "三产占 GDP 79%", "同上", TODAY],
    [2025, "金融业增加值", 8979.7, "亿元", "约全国 8%", "全国城市第 1", 9.7, "—", "上海统计局", TODAY],
    [2025, "信息传输/软件/IT 服务业", 7139.9, "亿元", "—", "—", 15.3, "增速最快板块", "上海统计局", TODAY],
    [2025, "工业增加值", "—", "亿元", "—", "—", 5.0, "规上工业产值 +4.6%", "上海统计局", TODAY],
    [2025, "进出口总额", 45100, "亿元", "—", "全国城市第 1", 5.6, "出口 +10.8% / 进口 +1.8%", "上海统计局", TODAY],
    [2025, "社会消费品零售总额", 16600.93, "亿元", "—", "全国城市第 1", 4.6, "—", "上海统计局", TODAY],
    [2025, "固定资产投资", "—", "亿元", "—", "—", 4.6, "工业投资 +20.0% 拉动", "上海统计局", TODAY],
    [2025, "跨国公司地区总部累计认定", 1060, "家", "全国第 1", "全国第 1", "—", "截至 2025.09; 2025 新增目标 60 家左右", "上海市商务委、求是网", TODAY],
    [2025, "外资研发中心累计认定", 631, "家", "全国第 1", "全国第 1", "—", "截至 2025.09", "上海市商务委", TODAY],
    [2025, "陆家嘴持牌金融机构", 970, "家", "—", "—", "—", "陆家嘴金融城单区域", "求是网, 上海市政府", TODAY],
    [2025, "陆家嘴跨国公司地区总部", 150, "家", "—", "—", "—", "陆家嘴单区域", "同上", TODAY],
]
fill_rows(ws, rows_02)

# ===================== 03 人口与人才 =====================
ws = wb["03_人口与人才"]
# Headers: 年份, 指标, 数值, 单位, 同比%, 5年CAGR%, 备注, 来源, 抓取日期
rows_03 = [
    [2025, "常住人口", 2485.41, "万人", "—", "—", "年末数据", "上海统计局", TODAY],
    [2025, "户籍人口", 1510.91, "万人", "—", "—", "占常住 60.8%", "上海统计局", TODAY],
    [2025, "非户籍常住人口", 974.50, "万人", "—", "—", "占常住 39.2%", "上海统计局", TODAY],
    [2025, "出生人口", 10.7, "万人", "—", "—", "出生率 4.31‰", "上海统计局", TODAY],
    [2025, "性别比 (男:女)", 106.6, "男/100女", "—", "—", "—", "上海统计局", TODAY],
    [2025, "人均可支配收入·全市", 91987, "元", 4.1, "—", "—", "上海统计局", TODAY],
    [2025, "人均可支配收入·城镇", 96842, "元", 4.0, "—", "—", "上海统计局", TODAY],
    [2025, "人均可支配收入·农村", 48122, "元", 5.4, "—", "—", "上海统计局", TODAY],
]
fill_rows(ws, rows_03)

# ===================== 04 财富盘 =====================
ws = wb["04_财富盘"]
# Headers: 年份, 口径, 上海数值, 全国数值, 上海占全国%, 同比%, 来源报告, URL, 抓取日期
rows_04 = [
    [2024, "千万资产高净值家庭 (待精确补)", "—", 130000, "—", "—", "胡润财富报告 2024/2025", "https://www.hurun.net/en-US/Info/", TODAY],
    [2024, "600万资产富裕家庭", "—", 5120000, "—", "—", "胡润财富报告 2024", "https://www.hurun.net", TODAY],
    [2024, "亿元资产超高净值家庭", "—", "—", "—", "—", "胡润, 上海/深圳超越北京 (待精确补)", "https://www.scmp.com/economy/china-economy/article/3300729/", TODAY],
    [2025, "胡润中国百富榜 (1000人门槛)", "—", "1000人门槛 USD 1B", "—", "—", "胡润 2025.10.29", "https://global.chinadaily.com.cn/a/202510/29/", TODAY],
]
fill_rows(ws, rows_04)

# ===================== 99 数据源 =====================
ws = wb["99_数据源"]
# Headers: 编号, 数据点, 数据来源, URL, 发布机构, 抓取日期, 口径说明, 备注
sources = [
    ["S001", "GFCI 39 (2026.03) 排名", "GFCI 39 报告", "https://www.longfinance.net/programmes/financial-centre-futures/global-financial-centres-index/", "Z/Yen + 中国(深圳)综合开发研究院", TODAY, "120 个金融中心整体竞争力评分", "上海排第 6, 评分 743"],
    ["S002", "GaWC 2024 世界城市等级", "GaWC World Cities 2024", "https://gawc.lboro.ac.uk/gawc-worlds/the-world-according-to-gawc/world-cities-2024/", "拉夫堡大学 GaWC", TODAY, "全球城市连接度评级", "上海 Alpha+"],
    ["S003", "Knight Frank PCI Q3 2025", "Prime Global Cities Index Q3 2025", "https://www.knightfrank.com/research/report-library/prime-global-cities-index-q3-2025-12571.aspx", "Knight Frank", TODAY, "46 城豪宅价格指数", "需付费下载详表"],
    ["S004", "上海 2025 GDP 等经济指标", "2025 国民经济运行情况", "https://english.shanghai.gov.cn/en-Latest-WhatsNew/20260121/", "上海市统计局", TODAY, "现价/可比价口径", "2025.01.21 发布"],
    ["S005", "上海 2025 统计公报", "2025年上海市国民经济和社会发展统计公报", "https://tjj.sh.gov.cn/tjgb/20260330/e0772941e8e041eaaad2df850b44ef98.html", "上海市统计局", TODAY, "全口径年度公报", "2026.03.30 发布"],
    ["S006", "上海 2025 居民收入", "2025年居民人均可支配收入", "https://tjj.sh.gov.cn/ydsj71/20260120/", "上海市统计局", TODAY, "城乡分组", "2026.01.20 发布"],
    ["S007", "上海跨国公司地区总部", "总部经济发展报道", "https://www.qstheory.cn/20251226/", "求是网 / 上海市商务委", TODAY, "累计认定数", "截至 2025.09 共 1060 家"],
    ["S008", "上海跨国公司地区总部支持措施", "上海市支持跨国公司地区总部提升能级的若干措施", "https://www.shanghai.gov.cn/nw12344/20250227/", "上海市政府办公厅", TODAY, "政策文件", "2025-2030 规划"],
    ["S009", "胡润财富报告 2024-2025", "Hurun Wealth Report", "https://www.hurun.net/en-US/Info/", "胡润研究院", TODAY, "千万/亿万资产家庭分布", "Shanghai/Shenzhen 反超北京"],
    ["S010", "上海人口数据 2025", "Shanghai Population", "https://english.shanghai.gov.cn/en-Overview/", "上海统计局", TODAY, "常住/户籍/非户籍", "年末数据"],
]
fill_rows(ws, sources)

wb.save(XLSX)
print(f"Phase 1 partial data saved → {XLSX}")
for sn in ["01_国际地位", "02_国内地位", "03_人口与人才", "04_财富盘", "99_数据源"]:
    print(f"  {sn}: {wb[sn].max_row - 1} rows")
