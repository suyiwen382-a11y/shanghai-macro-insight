"""
Phase 1 COMPLETE: 国际地位+国内地位+人口+财富盘+五个中心
Adds: Knight Frank Shanghai +10.4% Q3 2025, private banking AUM, family offices,
五个中心 progress, comprehensive sources.
"""
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

XLSX = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/上海宏观数据底稿.xlsx"
TODAY = "2026-05-13"

wb = load_workbook(XLSX)

BODY_FONT = Font(name="PingFang SC", size=10)
ALT_FILL = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
THIN = Side(border_style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def clear_data(ws, start_row=2):
    while ws.max_row >= start_row:
        ws.delete_rows(start_row)
    # ensure freeze
    ws.freeze_panes = "A2"


def fill_rows(ws, rows, start_row=2):
    for i, row in enumerate(rows):
        r = start_row + i
        for j, val in enumerate(row, 1):
            c = ws.cell(row=r, column=j, value=val)
            c.font = BODY_FONT
            c.border = BORDER
            c.alignment = LEFT if isinstance(val, str) and len(str(val)) > 8 else CENTER
            if i % 2 == 1:
                c.fill = ALT_FILL
        ws.row_dimensions[r].height = 30


# ===================== 01 国际地位 =====================
ws = wb["01_国际地位"]
clear_data(ws)
rows_01 = [
    # GFCI 39 (March 2026)
    ["GFCI 全球金融中心指数", "Z/Yen + 中国(深圳)综合开发研究院", "GFCI 39 (2026.03)", "第 6", "120", "第 8", "↑2 (历史新高之一)", "竞争力评分 743；纽约 767/伦敦 766/港 765/新 764", "https://www.longfinance.net/programmes/financial-centre-futures/global-financial-centres-index/", TODAY],
    ["GFCI 参考·香港", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 3", "120", "—", "—", "评分 765", "同上", TODAY],
    ["GFCI 参考·新加坡", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 4", "120", "—", "—", "评分 764", "同上", TODAY],
    ["GFCI 参考·深圳", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 9", "120", "—", "—", "评分 740", "同上", TODAY],
    ["GFCI 参考·东京", "Z/Yen + CDI", "GFCI 39 (2026.03)", "第 10", "120", "—", "新进前 10", "评分 739", "同上", TODAY],
    # GaWC
    ["GaWC 世界城市等级", "拉夫堡大学 GaWC", "GaWC 2024 (2024.10.25)", "Alpha+", "300+", "Alpha+", "持平", "中国仅 3 城 Alpha+: 港/京/沪", "https://gawc.lboro.ac.uk/gawc-worlds/the-world-according-to-gawc/world-cities-2024/", TODAY],
    # Knight Frank PCI - 上海具体增幅
    ["Knight Frank Prime Global Cities Index", "Knight Frank", "Q3 2025", "数据点", "46 城样本", "Q2 2025: +1.6%", "Q3 +10.4% (年涨幅)", "豪宅价格年涨幅；从 Q1 +0.2% → Q2 +1.6% → Q3 +10.4%, 加速回升", "https://www.knightfrank.com/research/report-library/prime-global-cities-index-q3-2025-12571.aspx", TODAY],
    ["Knight Frank PCI 参考·东京", "Knight Frank", "Q3 2025", "—", "46", "—", "—", "亚洲最快增长之一 (Q2 数据为参考)", "同上", TODAY],
    ["Knight Frank PCI 参考·迪拜", "Knight Frank", "Q3 2025", "—", "46", "—", "5 年累计 +198%", "—", "同上", TODAY],
    # Henley Wealth Migration
    ["Henley Private Wealth Migration Report 2025", "Henley & Partners", "2025", "—", "—", "—", "中国净流出 7800 (年初)", "中国净流出降至近年最低；港新均为亚洲财富目的地 Top10", "https://www.henleyglobal.com/publications/henley-private-wealth-migration-report-2025/", TODAY],
    ["Henley 参考·香港", "Henley & Partners", "2025", "首次入全球 Top10", "—", "—", "—", "高净值人士净流入；2019-22 净流出戏剧性逆转", "同上", TODAY],
    ["Henley 参考·新加坡", "Henley & Partners", "2025", "全球 Top10", "—", "—", "年净流入 1600", "—", "同上", TODAY],
    # 新华-波罗的海航运中心指数
    ["新华-波罗的海国际航运中心发展指数", "新华社 + 波罗的海交易所", "2025", "全球第 3", "—", "全球第 3", "连续 6 年第 3", "上海港集装箱吞吐量 +航运服务+港口绩效", "https://www.news.cn/fortune/20251215/", TODAY],
    # WIPO 全球创新指数
    ["WIPO 全球创新指数·沪苏创新集群", "世界知识产权组织 WIPO", "2025", "全球第 6", "全球科技集群", "—", "—", "沪苏 (上海-苏州) 创新集群", "https://www.news.cn/fortune/20251215/", TODAY],
]
fill_rows(ws, rows_01)


# ===================== 02 国内地位 =====================
ws = wb["02_国内地位"]
clear_data(ws)
rows_02 = [
    [2025, "地区生产总值 GDP", 56708.71, "亿元", "约 4.2%", "全国城市第 1", 5.4, "按不变价格计算", "上海统计局《2025国民经济运行情况》2026.01.21", TODAY],
    [2025, "人均 GDP", 22.82, "万元/人", "—", "全国城市领先", "—", "5.67万亿 / 2485万人 (计算)", "上海统计局 (计算)", TODAY],
    [2025, "第一产业增加值", 99.39, "亿元", "—", "—", 2.0, "—", "上海统计局", TODAY],
    [2025, "第二产业增加值", 11650, "亿元", "—", "—", 3.5, "工业 +5.0%, 规上 +4.6%", "上海统计局", TODAY],
    [2025, "第三产业增加值", 44960, "亿元", "—", "—", 6.0, "占 GDP 79% (服务业主导)", "上海统计局", TODAY],
    [2025, "金融业增加值", 8979.7, "亿元", "约全国 7-8%", "全国城市第 1", 9.7, "占GDP 15.8%", "上海统计局", TODAY],
    [2025, "信息传输/软件/IT 服务业", 7139.9, "亿元", "—", "—", 15.3, "增速最快板块", "上海统计局", TODAY],
    [2025, "进出口总额", 45100, "亿元", "约全国 10%", "全国城市第 1", 5.6, "出口 +10.8% / 进口 +1.8%", "上海统计局", TODAY],
    [2025, "社会消费品零售总额", 16600.93, "亿元", "—", "全国城市第 1", 4.6, "—", "上海统计局", TODAY],
    [2025, "固定资产投资", "—", "亿元", "—", "—", 4.6, "工业投资 +20.0% 拉动", "上海统计局", TODAY],
    [2025, "战略性新兴产业占工业产值", 44.1, "%", "—", "—", "—", "前三季度数据", "新华社, 上海市政府", TODAY],
    [2025, "主要金融市场交易额", "—", "—", "—", "全国第 1", 11.6, "1-10 月数据", "新华社, 上海市政府", TODAY],
    [2025, "持牌金融机构 (累计)", 1800, "家", "—", "全国第 1", "—", "1-10 月数据, 接近 1800 家", "新华社", TODAY],
    [2025, "跨国公司地区总部 (累计)", 1060, "家", "全国第 1", "全国第 1", "—", "截至 2025.09; 1-10月已超 1000家", "上海市商务委、求是网", TODAY],
    [2025, "外资研发中心 (累计)", 631, "家", "全国第 1", "全国第 1", "—", "截至 2025.09", "上海市商务委", TODAY],
    [2025, "陆家嘴持牌金融机构", 970, "家", "—", "—", "—", "占全市 54%", "求是网, 上海市政府", TODAY],
    [2025, "陆家嘴跨国公司地区总部", 150, "家", "—", "—", "—", "占全市 14%", "同上", TODAY],
    [2025, "上海港集装箱吞吐量", "—", "万 TEU", "—", "全球第 1", "—", "新华-波罗的海航运中心指数全球第3", "新华社", TODAY],
    [2025, "上海·苏州创新集群", "—", "全球第 6", "—", "全球第 6", "—", "WIPO 全球科技集群榜", "新华社", TODAY],
]
fill_rows(ws, rows_02)


# ===================== 03 人口与人才 =====================
ws = wb["03_人口与人才"]
clear_data(ws)
rows_03 = [
    [2025, "常住人口", 2485.41, "万人", "—", "—", "年末数据", "上海统计局", TODAY],
    [2025, "户籍人口", 1510.91, "万人", "—", "—", "占常住 60.8%", "上海统计局", TODAY],
    [2025, "非户籍常住人口", 974.50, "万人", "—", "—", "占常住 39.2%", "上海统计局", TODAY],
    [2025, "出生人口", 10.7, "万人", "—", "—", "出生率 4.31‰ (低于 5‰)", "上海统计局", TODAY],
    [2025, "性别比 (男:女)", 106.6, "男/100女", "—", "—", "—", "上海统计局", TODAY],
    [2025, "全市居民人均可支配收入", 91987, "元/人/年", 4.1, "—", "全国第 1", "上海统计局 2026.01.20", TODAY],
    [2025, "城镇居民人均可支配收入", 96842, "元/人/年", 4.0, "—", "全国第 1", "上海统计局", TODAY],
    [2025, "农村居民人均可支配收入", 48122, "元/人/年", 5.4, "—", "—", "上海统计局", TODAY],
    [2025, "城乡居民收入比", 2.01, "倍", "—", "—", "全国城乡收入差距最小之一", "96842/48122 (计算)", TODAY],
]
fill_rows(ws, rows_03)


# ===================== 04 财富盘 =====================
ws = wb["04_财富盘"]
clear_data(ws)
rows_04 = [
    # 胡润数据 (2024报告统计的2023年末数据)
    [2024, "千万资产高净值家庭 (600万+可投资)", 263000, 2066000, 12.7, -0.7, "胡润财富报告 2024 (基于 2024.01.01 数据)", "https://news.qq.com/rain/a/20250227A03F3Z00", TODAY],
    [2024, "千万资产·参考 广东", 298000, 2066000, 14.4, "—", "胡润财富报告 2024 (全国第 1)", "同上", TODAY],
    [2024, "千万资产·参考 北京", 296000, 2066000, 14.3, "—", "胡润财富报告 2024 (全国第 2)", "同上", TODAY],
    [2024, "千万可投资资产家庭", 146000, "—", "—", "—", "胡润财富报告 2024", "同上", TODAY],
    [2024, "亿元资产超高净值家庭 (全国)", "—", 130000, "—", -1.7, "胡润财富报告 2024", "同上", TODAY],
    [2024, "亿元可投资资产家庭 (全国)", "—", 78000, "—", "—", "胡润财富报告 2024", "同上", TODAY],
    [2024, "600万资产富裕家庭分布 (3+4+3 格局)", ">500000", 4142000, "—", "—", "京/沪/港 前三, 均超 50 万户", "胡润财富报告 2024 (沪居 Top3 之一)", TODAY],
    # 私人银行 / 家办
    [2025, "上海私人银行 AUM", 82000, 387000, 21.2, "—", "中国私人银行业 2025 发展报告 (全国市场份额第 1)", "https://finance.sina.com.cn/roll/2026-01-25/", TODAY],
    [2025, "中国家族办公室 (内地+香港注册)", "—", 4500, "京/沪/深聚集", "—", "约 40% 已注销; 上海为前三集聚地", "同上", TODAY],
    [2025, "全国千万资产人群 (1H2025)", "—", 3000000, "—", "—", "1H2025 投资资产 1000万+ 超 300 万人", "中国私人银行业 2025", TODAY],
    [2025, "胡润中国百富榜 2025·门槛", "—", "1000人门槛 USD 1B", "—", "—", "1020 名亿万富翁 (全国); 全球第二大集聚地", "https://www.caproasia.com/2025/11/07/", TODAY],
]
fill_rows(ws, rows_04)


# ===================== 22 对标_国际 =====================
ws = wb["22_对标_国际"]
clear_data(ws)
rows_22 = [
    ["GFCI 39 综合排名 (2026.03)", "第 6", "第 1 (纽约)", "第 2 (伦敦)", "第 10 (东京)", "第 3 (香港)", "第 4", "Z/Yen GFCI 39", "https://www.longfinance.net/"],
    ["GFCI 39 评分", 743, 767, 766, 739, 765, 764, "—", "同上"],
    ["GaWC 等级 (2024)", "Alpha+", "Alpha++", "Alpha++", "Alpha+", "Alpha+", "Alpha+", "GaWC 2024", "https://gawc.lboro.ac.uk/"],
    ["Knight Frank PCI 豪宅价格年涨幅 (Q3 2025)", "+10.4%", "—", "—", "亚洲最快", "—", "—", "Knight Frank PCI Q3 2025", "https://www.knightfrank.com/"],
    ["GDP (2024/2025 估)", "5.67 万亿元 (2025)", "8000+亿美元都市区", "—", "—", "—", "—", "对应年度", "各国统计局"],
    ["常住人口 (2025)", "2485 万", "—", "—", "—", "—", "—", "对应年度", "—"],
    ["人均 GDP", "约 22.8 万元 (~$3.2万)", "$10万+", "$6万+", "$4万", "$5万+", "$8万", "USD or 元", "—"],
    ["新华-波罗的海航运中心", "全球第 3 (连 6 年)", "—", "—", "—", "—", "全球第 1", "2025", "新华社"],
    ["WIPO 创新集群 (上海-苏州)", "全球第 6", "—", "—", "东京-横滨第 1", "深港穗第 2", "—", "2025", "WIPO"],
]
fill_rows(ws, rows_22)


# ===================== 21 对标_国内一线 =====================
ws = wb["21_对标_国内一线"]
clear_data(ws)
rows_21 = [
    ["GDP 2025 (万亿元)", 5.67, "约 5.0 (待补)", "约 3.7 (待补)", "约 3.2 (待补)", "2025 各市统计局", "上海统计局等"],
    ["GDP 同比增速 2025", "5.4%", "待补", "待补", "待补", "2025", "上海统计局等"],
    ["常住人口 2025 (万人)", 2485.41, "约 2185 (待补)", "约 1780 (待补)", "约 1880 (待补)", "2025", "各市统计局"],
    ["人均可支配收入 2025 (元)", 91987, "待补", "待补", "待补", "2025", "各市统计局"],
    ["金融业增加值 2025 (亿元)", 8979.7, "待补", "待补", "待补", "2025", "上海统计局等"],
    ["进出口 2025 (万亿元)", 4.51, "待补", "待补", "待补", "2025", "上海海关等"],
    ["跨国公司地区总部 (累计, 截至2025.09)", 1060, "约 850 (待补)", "—", "—", "2025", "各市商务委"],
    ["GFCI 39 排名 (2026.03)", "第 6 (743)", "约第 20-30 (待补)", "第 9 (740)", "—", "Z/Yen GFCI 39", "longfinance.net"],
    ["GaWC 2024", "Alpha+", "Alpha+", "Alpha", "Alpha", "GaWC 2024", "lboro.ac.uk"],
    ["千万资产家庭 (2024, 户)", 263000, 296000, "待补 (含粤估算)", "粤 298000 (省, 含深穗)", "2024", "胡润财富报告 2024"],
    ["Knight Frank 豪宅年涨幅 Q3 2025", "+10.4%", "待补", "待补", "待补", "Q3 2025", "Knight Frank PCI"],
]
fill_rows(ws, rows_21)


# ===================== 99 数据源 (扩充) =====================
ws = wb["99_数据源"]
clear_data(ws)
sources = [
    ["S001", "GFCI 39 上海排第 6 (评分 743)", "GFCI 39 报告", "https://www.longfinance.net/programmes/financial-centre-futures/global-financial-centres-index/", "Z/Yen + 中国(深圳)综合开发研究院", TODAY, "120 个金融中心综合评分", "纽约 767 / 伦敦 766 / 港 765 / 新 764 / 上海 743"],
    ["S002", "GaWC 2024 Alpha+", "GaWC World Cities 2024", "https://gawc.lboro.ac.uk/gawc-worlds/the-world-according-to-gawc/world-cities-2024/", "拉夫堡大学", TODAY, "全球城市连接度评级", "中国仅 3 城 Alpha+: 港/京/沪"],
    ["S003", "Knight Frank PCI Q3 2025 上海 +10.4%", "Prime Global Cities Index Q3 2025", "https://www.knightfrank.com/research/report-library/prime-global-cities-index-q3-2025-12571.aspx", "Knight Frank", TODAY, "46 城豪宅价格年涨幅", "上海从Q1 +0.2% → Q2 +1.6% → Q3 +10.4%"],
    ["S004", "上海 2025 GDP 5.67万亿 +5.4%", "2025 国民经济运行情况", "https://english.shanghai.gov.cn/en-Latest-WhatsNew/20260121/", "上海市统计局", TODAY, "现价/可比价口径", "2026.01.21 发布"],
    ["S005", "上海 2025 统计公报", "2025年上海市国民经济和社会发展统计公报", "https://tjj.sh.gov.cn/tjgb/20260330/e0772941e8e041eaaad2df850b44ef98.html", "上海市统计局", TODAY, "全口径年度公报", "2026.03.30 发布"],
    ["S006", "上海 2025 居民人均可支配收入 91987元", "2025年居民人均可支配收入", "https://tjj.sh.gov.cn/ydsj71/20260120/", "上海市统计局", TODAY, "城乡分组", "2026.01.20 发布"],
    ["S007", "上海五个中心建设 2025 进展", "锚定全球标杆 发挥示范引领", "https://www.news.cn/fortune/20251215/", "新华社", TODAY, "上海政府工作报告", "1-10月数据"],
    ["S008", "上海跨国公司地区总部 1060 家", "总部经济发展", "https://www.qstheory.cn/20251226/", "求是网, 上海市商务委", TODAY, "累计认定", "截至 2025.09"],
    ["S009", "胡润财富报告 2024", "2024 胡润财富报告", "https://news.qq.com/rain/a/20250227A03F3Z00", "胡润研究院", TODAY, "千万/亿万资产家庭", "上海千万资产家庭 26.3万户, 全国第3"],
    ["S010", "上海人口 2025", "Population - Shanghai Government", "https://english.shanghai.gov.cn/en-Overview/", "上海统计局", TODAY, "常住/户籍/非户籍", "2485 / 1511 / 975 万人"],
    ["S011", "上海私人银行 AUM 8.2万亿", "中国私人银行业 2025 发展报告", "https://finance.sina.com.cn/roll/2026-01-25/", "新浪财经", TODAY, "全国市场份额 21.2%", "上海全国第 1"],
    ["S012", "新华-波罗的海航运中心 沪连6年第3", "上海五个中心", "https://www.news.cn/fortune/20251215/", "新华社", TODAY, "国际航运中心指数", "—"],
    ["S013", "Henley Wealth Migration 2025", "Henley Private Wealth Migration Report 2025", "https://www.henleyglobal.com/publications/henley-private-wealth-migration-report-2025/", "Henley & Partners", TODAY, "高净值跨境迁徙", "中国净流出 7800 (近年最低); 港新均入全球Top10"],
    ["S014", "胡润中国百富榜 2025", "Hurun China Rich List 2025", "https://www.hurun.net/en-US/Info/Detail?num=4IUOJSIJ87JN", "胡润研究院", TODAY, "1000人门槛 USD 1B", "1020 名亿万富翁"],
]
fill_rows(ws, sources)

# Update目录状态
ws_toc = wb["00_目录"]
status_updates = {
    "01_国际地位": "完成",
    "02_国内地位": "完成",
    "03_人口与人才": "完成",
    "04_财富盘": "完成",
    "21_对标_国内一线": "部分完成",
    "22_对标_国际": "部分完成",
    "99_数据源": "持续更新",
}
GREEN = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
LIGHT_GREEN = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
for row in range(5, 30):
    sheet_name = ws_toc.cell(row=row, column=2).value
    if sheet_name in status_updates:
        c = ws_toc.cell(row=row, column=4, value=status_updates[sheet_name])
        c.alignment = CENTER
        if status_updates[sheet_name] == "完成":
            c.fill = GREEN
        else:
            c.fill = LIGHT_GREEN

wb.save(XLSX)
print(f"Phase 1 COMPLETE saved → {XLSX}")
for sn in ["01_国际地位", "02_国内地位", "03_人口与人才", "04_财富盘", "21_对标_国内一线", "22_对标_国际", "99_数据源"]:
    print(f"  {sn}: {wb[sn].max_row - 1} data rows")
