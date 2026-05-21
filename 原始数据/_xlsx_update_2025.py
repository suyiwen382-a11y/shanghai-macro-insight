"""更新 xlsx：04_财富盘 用 2025 胡润数据；06_2035规划 加十五五；99_数据源 补充。"""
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
        ws.row_dimensions[r].height = 32


# ============== 04 财富盘 重写 (2025 胡润数据) ==============
ws = wb["04_财富盘"]
clear_data(ws)
# Headers: 年份, 口径, 上海数值, 全国数值, 上海占全国%, 同比%, 来源报告, URL, 抓取日期
rows_04 = [
    # 中国财富金字塔 - 2025 数据
    [2025, "国际超高净值家庭 (净资产 3000万美元+)", "—", 86000, "—", -2.3, "胡润百富 2025 白皮书 (基于 2025.01.01 数据)", "胡润百富 2025", TODAY],
    [2025, "可投资 3000万美元+ 家庭", "—", 53900, "—", -2.3, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],
    [2025, "超高净值家庭 (净资产亿元人民币+)", "—", 130500, "—", -1.7, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],
    [2025, "可投资亿元+ 家庭", "—", 78300, "—", -1.7, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],
    [2025, "高净值家庭 (净资产千万人民币+)", "—", 2066000, "—", -0.8, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],
    [2025, "可投资千万+ 家庭 (全国)", "—", 1088900, "—", -0.8, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],
    [2025, "富裕家庭 (净资产 600万人民币+)", "—", 5128000, "—", -0.3, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],
    [2025, "可投资 600万+ 家庭", "—", 1846000, "—", -0.3, "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],

    # 上海千万资产分布
    [2025, "上海千万资产高净值家庭 (净资产)", 263000, 2066000, 12.73, -0.7, "胡润百富 2025 白皮书 全国第 3", "胡润百富 2025", TODAY],
    [2025, "上海可投资千万+ 家庭", 146000, 1088900, 13.41, "—", "胡润百富 2025 白皮书", "胡润百富 2025", TODAY],

    # 全国 TOP5 城市对比
    [2025, "千万家庭 TOP1 北京", 296500, 2066000, 14.35, -0.8, "胡润百富 2025 白皮书 (城市口径)", "胡润百富 2025", TODAY],
    [2025, "千万家庭 TOP2 上海", 263000, 2066000, 12.73, -0.7, "胡润百富 2025 白皮书 (城市口径)", "胡润百富 2025", TODAY],
    [2025, "千万家庭 TOP3 香港", 208000, 2066000, 10.07, -0.7, "胡润百富 2025 白皮书 (城市口径)", "胡润百富 2025", TODAY],
    [2025, "千万家庭 TOP4 深圳", 77200, 2066000, 3.74, -2.3, "胡润百富 2025 白皮书 (城市口径)", "胡润百富 2025", TODAY],
    [2025, "千万家庭 TOP5 广州", 71000, 2066000, 3.44, -2.2, "胡润百富 2025 白皮书 (城市口径)", "胡润百富 2025", TODAY],

    # 高净值家庭构成
    [2025, "高净值家庭构成 · 企业主", 54, 100, "—", 2.0, "胡润百富 2025 白皮书 (+2 pp)", "胡润百富 2025", TODAY],
    [2025, "高净值家庭构成 · 金领", 34, 100, "—", 0, "胡润百富 2025 白皮书 (持平)", "胡润百富 2025", TODAY],
    [2025, "高净值家庭构成 · 职业股民", 7, 100, "—", -1.0, "胡润百富 2025 白皮书 (-1 pp)", "胡润百富 2025", TODAY],
    [2025, "高净值家庭构成 · 不动产投资者", 5, 100, "—", -1.0, "胡润百富 2025 白皮书 (-1 pp); 自住房均 1000万+", "胡润百富 2025", TODAY],

    # 财富盘其他关键
    [2025, "上海私人银行 AUM", 82000, 387000, 21.2, "—", "中国私人银行业 2025 发展报告 全国第 1", "私人银行业 2025", TODAY],
    [2025, "全国千万投资资产人群 (1H2025)", "—", 3000000, "—", "—", "1H2025 超 300 万人", "私人银行业 2025", TODAY],
    [2025, "中国十亿美金企业家 (全球富豪榜)", "—", 823, "—", "—", "胡润全球富豪榜 2025.03.27 十年首次跌至第二", "胡润全球富豪榜 2025", TODAY],
    [2025, "高净值家庭关键变化", "—", "—", "—", "—", "2025 为 16 年来第三次下降 (前两次 2019/2023)", "胡润百富 2025", TODAY],
]
fill_rows(ws, rows_04)


# ============== 06 2035 规划 - 加入十五五信息 ==============
ws = wb["06_2035规划"]
# 不清除现有内容，只追加十五五行
target_row = ws.max_row + 1
phase15_rows = [
    ["十五五·总纲", "发布日期", "上海市国民经济和社会发展第十五个五年规划纲要 2026.02.12 发布", "—", "十五五开局之年", "https://www.shanghai.gov.cn/nw12344/20260210/86c10a3ea525407e84d4d7354c8fcb4e.html"],
    ["十五五·时间锚点", "2030 年节点", "五个中心核心功能持续跃升; 碳达峰", "—", "五个中心建设延续推进", "同上"],
    ["十五五·时间锚点", "2035 年节点", "基本建成具有世界影响力的社会主义现代化国际大都市", "—", "与 2035 总规对齐", "同上"],
    ["十五五·空间格局", "格局延续", "中心辐射、两翼齐飞、新城发力、南北转型", "—", "延续五个新城战略", "同上"],
    ["十五五·住房目标", "定性目标", "推动就业、住房、教育、医疗、养老、托幼等公共服务更加普惠优质", "尚无具体指标", "专项规划暂未单独发布", "同上"],
    ["十五五·住房目标", "城市更新", "高质量开展城市更新", "—", "延续 2021 条例+2026 行动方案", "同上"],
    ["十五五·立法规划", "纳入修订", "城市更新条例、建筑市场管理条例 等修订纳入十五五立法规划", "—", "条例可能进一步迭代", "https://zjw.sh.gov.cn/fzzfjs/20260327/"],
    ["十五五·专项规划", "住建委编制中", "住房和城乡建设管理领域立法中长期发展规划 (2026-2030)", "编制中", "可能 2026 下半年陆续发布", "同上"],
]
for i, row in enumerate(phase15_rows):
    for j, val in enumerate(row, 1):
        cell = ws.cell(row=target_row + i, column=j, value=val)
        cell.font = BODY_FONT
        cell.border = BORDER
        cell.alignment = LEFT if isinstance(val, str) and len(str(val)) > 8 else CENTER
        if i % 2 == 1:
            cell.fill = ALT_FILL
    ws.row_dimensions[target_row + i].height = 32


# ============== 99 数据源 - 补充 2025 数据点 ==============
ws = wb["99_数据源"]
target_row = ws.max_row + 1
new_sources = [
    ["S028", "胡润 2025 上海千万家庭 26.3 万户 (-0.7%)", "2025 中国高净值人群金融投资需求与趋势白皮书", "本地 PDF: /Users/sudawen/Desktop/丽兹行/客户需求/胡润百富2025中国高净值人群金融投资需求与趋势白皮书.pdf", "胡润百富 + 万通保险", TODAY, "2025.03 发布; 基于 2025.01.01 数据", "替代之前的 2024 版"],
    ["S029", "Knight Frank PIRI 100 上海 2025 -5.0%", "The Wealth Report 2026", "https://www.knightfrank.com/research/article/2026/4/piri-100-ultimate-prime-residential-property-index", "Knight Frank", TODAY, "PIRI 100 年度排名", "上海第 95; 修正之前 +10.4% (实为 2024.9 数据)"],
    ["S030", "Knight Frank PIRI 上海 2024 +10.4%", "The Wealth Report 2025", "https://www.scribd.com/document/853376149/Knight-Frank-The-Wealth-Report-2025", "Knight Frank", TODAY, "截至 2024.09 12 个月年涨幅", "排第 3 位"],
    ["S031", "Knight Frank PIRI 上海 2023 +8.6%", "The Wealth Report 2024", "https://content.knightfrank.com/resources/knightfrank.com/wealthreport/the-wealth-report-2024.pdf", "Knight Frank", TODAY, "2023 全年年涨幅", "—"],
    ["S032", "上海十五五规划纲要", "上海市国民经济和社会发展第十五个五年规划纲要", "https://www.shanghai.gov.cn/nw12344/20260210/86c10a3ea525407e84d4d7354c8fcb4e.html", "上海市政府", TODAY, "2026.02.12 发布", "围绕 2030/2035 两个节点"],
    ["S033", "十五五立法规划", "上海市住房和城乡建设领域立法中长期发展规划", "https://zjw.sh.gov.cn/fzzfjs/20260327/", "上海市住建委", TODAY, "2026-2030 编制中", "城更条例修订纳入"],
    ["S034", "胡润中国十亿美金企业家 823 位", "2025 胡润全球富豪榜", "https://www.hurun.net", "胡润研究院", TODAY, "2025.03.27 发布", "十年来首次跌至全球第二"],
]
for i, row in enumerate(new_sources):
    for j, val in enumerate(row, 1):
        cell = ws.cell(row=target_row + i, column=j, value=val)
        cell.font = BODY_FONT
        cell.border = BORDER
        cell.alignment = LEFT if isinstance(val, str) and len(str(val)) > 8 else CENTER
        if i % 2 == 1:
            cell.fill = ALT_FILL

wb.save(XLSX)
print(f"xlsx updated:")
for sn in ["04_财富盘", "06_2035规划", "99_数据源"]:
    print(f"  {sn}: {wb[sn].max_row - 1} data rows")
