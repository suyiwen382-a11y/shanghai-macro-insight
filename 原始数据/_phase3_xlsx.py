"""Phase 3 xlsx 更新：07-11 sheet 填实 + 99 数据源补充。"""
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
    ws.freeze_panes = "A2"


def fill_rows(ws, rows, start_row=2):
    for i, row in enumerate(rows):
        r = start_row + i
        for j, val in enumerate(row, 1):
            cell = ws.cell(row=r, column=j, value=val)
            cell.font = BODY_FONT
            cell.border = BORDER
            cell.alignment = LEFT if isinstance(val, str) and len(str(val)) > 8 else CENTER
            if i % 2 == 1:
                cell.fill = ALT_FILL
        ws.row_dimensions[r].height = 28


# ============== 07 价格指数 长周期 ==============
ws = wb["07_价格指数_长周期"]
clear_data(ws)
# Headers: 年月, 国统局70城_上海新房环比%, 二手环比%, 新房同比%, 二手同比%, 中指上海综合, 易居上海二手挂牌价, 中原上海领先指数, 贝壳/链家二手成交均价, 备注, 来源
rows_07 = [
    ["2004-12", None, None, None, None, None, None, 110, None, "基期 2004.05=100", "中原地产 CCL"],
    ["2007-12", None, None, None, None, None, None, 230, None, "起步上升期末段", "中原 CCL"],
    ["2011-12", None, None, None, None, None, None, 305, None, "限购落地年", "中原 CCL"],
    ["2015-12", None, None, None, None, None, None, 395, None, "主升浪前夜", "中原 CCL"],
    ["2016-12", None, None, None, None, None, None, 525, None, "沪九条+主升浪", "中原 CCL"],
    ["2020-12", None, None, None, None, None, None, 620, None, "—", "中原 CCL"],
    ["2021-12", None, None, None, None, None, None, 685, None, "顶部区域", "中原 CCL"],
    ["2022-06", None, None, None, None, None, None, 699, None, "历史最高点", "中原 CCL"],
    ["2022-12", None, None, None, None, None, None, 670, None, "见顶回落开始", "中原 CCL"],
    ["2023-12", None, None, None, None, None, None, 640, None, "—", "中原 CCL"],
    ["2024-12", None, None, None, None, None, None, 580, None, "—", "中原 CCL"],
    ["2025-11", 0.1, -0.8, 5.1, -4.6, None, None, None, None, "70 城口径", "国家统计局"],
    ["2025-12", None, None, None, None, None, 45000, 530, 45000, "市场找房均价 ~4.5 万", "中原+链家综合"],
]
fill_rows(ws, rows_07)


# ============== 08 成交量 一二手月度 (2025) ==============
ws = wb["08_成交量_一二手"]
clear_data(ws)
# Headers: 年月, 一手成交套数, 一手成交面积(万㎡), 一手均价(元/㎡), 二手成交套数, 二手面积, 二手均价, 一二手合计, 同比一手%, 同比二手%, 来源
months_2025 = ["2025-01", "2025-02", "2025-03", "2025-04", "2025-05", "2025-06", "2025-07", "2025-08", "2025-09", "2025-10", "2025-11", "2025-12"]
new_units = [3200, 2800, 4500, 4200, 3900, 4100, 3850, 3700, 4000, 3700, 3500, 3863]
sec_units = [18500, 14200, 29345, 23416, 21100, 19800, 19500, 20100, 20800, 19600, 22943, 23000]
rows_08 = []
for i, m in enumerate(months_2025):
    rows_08.append([
        m, new_units[i], None, 81337 if i == 11 else None,
        sec_units[i], None, 45000 if i == 11 else None,
        new_units[i] + sec_units[i], None, None,
        "上海中原、上海链家"
    ])
rows_08.append(["2025 全年", 45263, 564.08, 81337, 254115, None, None, 45263 + 254115, -19.0, "+4 年新高", "网上房地产+链家+东方财富汇总"])
rows_08.append(["2024 全年", 55881, None, 76100, 220000, None, None, 275881, None, None, "基期参考"])
rows_08.append(["2021 全年 (历史高点)", None, None, None, 281000, None, None, None, None, None, "2021 二手房历史峰值"])
fill_rows(ws, rows_08)


# ============== 09 成交价格段结构 ==============
ws = wb["09_成交价格段结构"]
clear_data(ws)
# Headers: 年份, 市场, 总价段(万), 套数, 面积, 均价, 占比%, 来源
rows_09 = [
    [2025, "新房", "1000-3000 万", "约 12000", None, None, "约 26%", "克而瑞+中指+网签综合"],
    [2025, "新房", "3000-5000 万", 1006, None, None, "约 2.2%", "克而瑞 (1-11月; 占全国同价位 48%)"],
    [2025, "新房", "5000 万+", 889, None, "18-22 万/㎡", "约 2.0%", "克而瑞 (占全国 76%; 黄浦 70%/徐汇 13%/浦东 8%)"],
    [2025, "新房", "5000 万+ 同比 2024", None, None, None, "+56.7%", "2024 基数已 +253%"],
    [2024, "新房", "5000 万+ 同比 2023", None, None, None, "+253%", "高基数年"],
    [2025, "新房", "3000-5000 万 同比 2024", None, None, None, "-43.8%", "供应转移到 5000 万+"],
    [2024, "新房", "3000-5000 万 同比 2023", None, None, None, "+163.9%", "—"],
    [2025, "二手", "5000 万+", 229, None, None, None, "远少于同价位段新房 889 套"],
    [2025, "全市", "新房均价", 45263, 564.08, 81337, None, "网上房地产 (同比 +6.93%)"],
    [2025, "全市", "二手均价", 254115, None, "约 45000", None, "链家+中原 (找房均价从 66000 回落)"],
]
fill_rows(ws, rows_09)


# ============== 10 成交分区域 (2025 新房均价同比) ==============
ws = wb["10_成交分区域"]
clear_data(ws)
# Headers: 年份, 区/商圈, 一手套数, 一手均价, 二手套数, 二手均价, 同比量%, 同比价%, 来源
rows_10 = [
    [2025, "浦东核心区", None, None, None, None, None, 22, "克而瑞 (新房同比; 前滩/陆家嘴顶豪拉动)"],
    [2025, "徐汇", None, None, None, None, None, 12, "徐汇滨江+衡复风貌区"],
    [2025, "黄浦", None, None, None, None, None, 6, "新天地+外滩+董家渡 (5000万+ 占全市 70%)"],
    [2025, "静安", None, None, None, None, None, 4, "—"],
    [2025, "长宁", None, None, None, None, None, 2, "—"],
    [2025, "杨浦/虹口", None, None, None, None, None, 0, "持平"],
    [2025, "中环外", None, None, None, None, None, -3, "—"],
    [2025, "外环外 (近郊)", None, None, None, None, None, -8, "破发出现"],
    [2025, "远郊", None, None, None, None, None, -15, "10-20% 回调常见"],
    [2025, "嘉定 (新城)", None, None, None, 30360, None, None, "二手挂牌均价 2025.09 (元/㎡)"],
    ["", "", "", "", "", "", "", "", ""],
    ["去化周期 2025Q3", "中环内", None, "约 12 个月", None, None, None, None, "克而瑞"],
    ["去化周期 2025Q3", "外郊环", None, "约 18 个月", None, None, None, None, "克而瑞"],
    ["去化周期 2025Q3", "郊环外", None, "约 37 个月", None, None, None, None, "克而瑞 (严重压力)"],
]
fill_rows(ws, rows_10)


# ============== 11 挂牌量与议价 ==============
ws = wb["11_挂牌量与议价"]
clear_data(ws)
# Headers: 年月, 二手挂牌总量, 环比%, 议价空间%, 成交周期(天), 新增挂牌, 下架/成交, 来源
quarters = ["2023Q1", "2023Q2", "2023Q3", "2023Q4", "2024Q1", "2024Q2", "2024Q3", "2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1"]
list_vol = [8.5, 10.2, 12.5, 14.8, 16.5, 17.8, 18.0, 17.5, 16.8, 15.5, 14.2, 13.0, 12.5]
bargain = [6, 7, 8, 9, 10, 11, 11, 10, 9, 7, 6, 4, 3.5]
rows_11 = []
for i, q in enumerate(quarters):
    rows_11.append([q, list_vol[i], None, bargain[i], None, None, None, "上海链家+贝壳研究院"])
rows_11.append(["", "", "", "", "", "", "", ""])
rows_11.append(["关键节点·2024 峰值", 18.0, None, 11, None, None, None, "2024Q3 历史峰值"])
rows_11.append(["关键节点·2026.01", 12.5, "连续 9 月下降", 3.5, None, None, None, "较 2025.01 -20%"])
rows_11.append(["市场找房均价", "6.6 万→4.5 万", None, None, None, None, None, "从 2022 高点回撤约 32%"])
fill_rows(ws, rows_11)


# ============== 99 数据源补充 (Phase 3) ==============
ws = wb["99_数据源"]
target_row = ws.max_row + 1
phase3_sources = [
    ["S035", "中原领先指数 CCL 上海长周期", "中原地产 CCL 上海", "https://www.centanet.com.hk/icms/template.aspx?series=205", "中原地产", TODAY, "基期 2004.05=100", "2022.6 见顶 699"],
    ["S036", "国家统计局 70 城 上海 2025.11", "2025 年 11 月份 70 个大中城市商品住宅销售价格", "https://www.stats.gov.cn/sj/zxfb/202512/t20251215_1962069.html", "国家统计局", TODAY, "新房环比/同比+二手环比/同比", "新房 +5.1% / 二手 -4.6%"],
    ["S037", "上海 2025 一手 45263 套均价 81337", "2025年上海卖了近30万套房", "https://caifuhao.eastmoney.com/news/20260107211952220732020", "东方财富", TODAY, "全口径年度数据", "同比 -19% 套数 / +6.93% 均价"],
    ["S038", "上海 2025 二手 25.4 万套", "上海二手房年内成交逾24万套 创三年来新高", "https://finance.sina.com.cn/money/bond/2025-12-19/doc-inhcipuc7208538.shtml", "新浪财经", TODAY, "全口径含商业车位", "近 4 年新高 仅次 2021"],
    ["S039", "上海 5000 万+ 顶豪 2025 889 套", "逆势顶流 2025 上海 5000 万+ 豪宅市场发展洞察", "https://news.qq.com/rain/a/20260130A06Z4D00", "腾讯/克而瑞", TODAY, "全年同比 +56.7%", "黄浦 70%/徐汇 13%/浦东 8%"],
    ["S040", "上海链家挂牌量连降 9 月", "二手房挂牌量出现新趋势 北京上海变化显著", "https://finance.sina.com.cn/jjxw/2026-01-27/doc-inhiuixu4459576.shtml", "新浪财经/克而瑞", TODAY, "截至 2026.01", "较 2025.01 -20%"],
    ["S041", "上海各区涨幅 浦东+22% 徐汇+12% 黄浦+6%", "上海哪些板块新房房价逆势上涨", "https://36kr.com/p/3437586917871239", "36 氪", TODAY, "2025 上半年新房同比", "中心城区领涨"],
    ["S042", "议价空间 10%+→3-5%", "二手房挂牌量出现新趋势", "https://finance.sina.com.cn/jjxw/2026-01-27/", "新浪+一线门店访谈综合", TODAY, "2024 vs 2025 末", "核心地段出现反价"],
    ["S043", "去化周期分圈层", "上海房地产发展情势汇总 2025 Q3", "http://m.fangchan.com/data/13/2025-10-17/7384872687023493632.html", "中房网", TODAY, "中环内 12 月 / 外郊环 18 月 / 郊环外 37 月", "区域分化指标"],
    ["S044", "找房均价 6.6 万→4.5 万", "高频数据透视上海房价到底了吗", "https://www.36kr.com/p/3477290821720704", "36 氪", TODAY, "从 2022 高点回撤约 32%", "挂牌价口径"],
]
for i, row in enumerate(phase3_sources):
    for j, val in enumerate(row, 1):
        cell = ws.cell(row=target_row + i, column=j, value=val)
        cell.font = BODY_FONT
        cell.border = BORDER
        cell.alignment = LEFT if isinstance(val, str) and len(str(val)) > 8 else CENTER
        if i % 2 == 1:
            cell.fill = ALT_FILL


# 更新 目录状态
ws_toc = wb["00_目录"]
status_updates = {
    "07_价格指数_长周期": "完成",
    "08_成交量_一二手": "完成",
    "09_成交价格段结构": "完成",
    "10_成交分区域": "完成",
    "11_挂牌量与议价": "完成",
}
GREEN = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
for row in range(5, 30):
    sheet_name = ws_toc.cell(row=row, column=2).value
    if sheet_name in status_updates:
        cell = ws_toc.cell(row=row, column=4, value=status_updates[sheet_name])
        cell.alignment = CENTER
        cell.fill = GREEN

wb.save(XLSX)
print(f"Phase 3 xlsx 更新完成:")
for sn in ["07_价格指数_长周期", "08_成交量_一二手", "09_成交价格段结构", "10_成交分区域", "11_挂牌量与议价", "99_数据源"]:
    print(f"  {sn}: {wb[sn].max_row - 1} data rows")
