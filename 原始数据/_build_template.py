"""
Build xlsx scaffolding for Shanghai macro data底稿.
Each sheet has a standard header so future data can drop in directly.
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/上海宏观数据底稿.xlsx"

HEADER_FILL = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
HEADER_FONT = Font(name="PingFang SC", size=11, bold=True, color="FFFFFF")
SUBHEAD_FILL = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
SUBHEAD_FONT = Font(name="PingFang SC", size=10, bold=True, color="1F3864")
BODY_FONT = Font(name="PingFang SC", size=10)
THIN = Side(border_style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)


def style_header(ws, headers, widths=None):
    for idx, h in enumerate(headers, 1):
        c = ws.cell(row=1, column=idx, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = CENTER
        c.border = BORDER
        if widths and idx <= len(widths):
            ws.column_dimensions[get_column_letter(idx)].width = widths[idx - 1]
    ws.row_dimensions[1].height = 28
    ws.freeze_panes = "A2"


def add_note_row(ws, row, note):
    ws.cell(row=row, column=1, value=note).font = Font(name="PingFang SC", size=9, italic=True, color="808080")


wb = Workbook()

# ============ 00 目录 ============
ws = wb.active
ws.title = "00_目录"
ws.column_dimensions["A"].width = 6
ws.column_dimensions["B"].width = 26
ws.column_dimensions["C"].width = 60
ws.column_dimensions["D"].width = 14
ws.cell(row=1, column=1, value="上海宏观数据底稿").font = Font(name="PingFang SC", size=16, bold=True, color="1F3864")
ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=4)
ws.cell(row=2, column=1, value="数据口径：截至 2026 年 4 月｜仅公开数据｜配套：上海宏观数据洞察.md").font = Font(name="PingFang SC", size=10, italic=True, color="595959")
ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=4)

toc_header = ["#", "Sheet", "内容", "状态"]
for idx, h in enumerate(toc_header, 1):
    c = ws.cell(row=4, column=idx, value=h)
    c.fill = HEADER_FILL
    c.font = HEADER_FONT
    c.alignment = CENTER

toc = [
    ("01", "01_国际地位", "GFCI/GaWC/Knight Frank PCI/Henley/Savills 等国际指数", "待填"),
    ("02", "02_国内地位", "GDP/人均GDP/金融业/总部/独角兽/上市公司", "待填"),
    ("03", "03_人口与人才", "常住/户籍/净流入/老龄化/外籍/海归/落户", "待填"),
    ("04", "04_财富盘", "胡润高净值/招行-贝恩/家办/私行AUM", "待填"),
    ("05", "05_政策时间线", "2003-2026 限购限价限售首付利率税收人才", "待填"),
    ("06", "06_2035规划", "2035总规/五个新城/城市更新/保租房", "待填"),
    ("07", "07_价格指数_长周期", "国统局70城/中指/易居/中原/链家 二手指数", "待填"),
    ("08", "08_成交量_一二手", "一手网签/二手网签 月度数据", "待填"),
    ("09", "09_成交价格段结构", "分总价段/分单价段 成交占比", "待填"),
    ("10", "10_成交分区域", "16区+核心商圈 量价", "待填"),
    ("11", "11_挂牌量与议价", "二手挂牌量/议价空间/成交周期", "待填"),
    ("12", "12_新房开盘去化", "月度开盘数/认购套数/去化率/TOP榜", "待填"),
    ("13", "13_新房备案均价", "分区/分项目 备案均价", "待填"),
    ("14", "14_土地市场", "供应/成交/楼面价/溢价率/拿地房企", "待填"),
    ("15", "15_解禁潮", "2026起限售解禁项目清单", "内部数据"),
    ("16", "16_商圈卡", "12个商圈古今/供应/未来", "待填"),
    ("17", "17_风貌别墅", "存量/分布/近10年成交/价格", "待填"),
    ("18", "18_新规新盘四代", "得房率/容积率/装标升级", "待填"),
    ("19", "19_法拍", "法拍量/折价率", "待填"),
    ("20", "20_买家结构", "户籍迁入/海归/人才/外籍", "待填"),
    ("21", "21_对标_国内一线", "京沪深广 量价对比", "待填"),
    ("22", "22_对标_国际", "纽约/伦敦/东京/香港/新加坡 对比", "待填"),
    ("99", "99_数据源", "所有数据来源与抓取日期", "底表"),
]

for i, (no, sheet_name, desc, status) in enumerate(toc, 5):
    ws.cell(row=i, column=1, value=no).alignment = CENTER
    ws.cell(row=i, column=2, value=sheet_name)
    ws.cell(row=i, column=3, value=desc)
    c4 = ws.cell(row=i, column=4, value=status)
    if status == "待填":
        c4.fill = PatternFill(start_color="FFE699", end_color="FFE699", fill_type="solid")
    elif status == "内部数据":
        c4.fill = PatternFill(start_color="F4B084", end_color="F4B084", fill_type="solid")
    else:
        c4.fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    c4.alignment = CENTER

# ============ 通用建表函数 ============
def make_sheet(name, headers, widths=None, notes=None):
    ws = wb.create_sheet(name)
    style_header(ws, headers, widths)
    if notes:
        for i, note in enumerate(notes):
            add_note_row(ws, 2 + i, note)

# 01 国际地位
make_sheet(
    "01_国际地位",
    ["指数名称", "发布机构", "最新一期", "上海排名", "全球总样本", "上一期排名", "变化", "口径", "来源URL", "抓取日期"],
    [22, 22, 14, 12, 12, 12, 10, 30, 40, 12],
)

# 02 国内地位
make_sheet(
    "02_国内地位",
    ["年份", "指标", "上海数值", "单位", "全国占比%", "排名", "同比%", "口径", "来源", "抓取日期"],
    [10, 28, 14, 10, 10, 10, 10, 24, 28, 12],
)

# 03 人口与人才
make_sheet(
    "03_人口与人才",
    ["年份", "指标", "数值", "单位", "同比%", "5年CAGR%", "备注", "来源", "抓取日期"],
    [10, 28, 14, 10, 10, 10, 28, 28, 12],
)

# 04 财富盘
make_sheet(
    "04_财富盘",
    ["年份", "口径(千万/亿万/家办/UHNW)", "上海数值", "全国数值", "上海占全国%", "同比%", "来源报告", "URL", "抓取日期"],
    [10, 22, 12, 12, 12, 10, 28, 36, 12],
)

# 05 政策时间线
make_sheet(
    "05_政策时间线",
    ["生效日期", "政策名称", "发布机构", "类型(限购/限价/限售/首付/利率/税收/人才/规划)", "核心要点", "影响标的", "对市场的影响", "原文URL"],
    [12, 36, 16, 22, 50, 22, 36, 36],
)

# 06 2035规划
make_sheet(
    "06_2035规划",
    ["分项", "条款/章节", "核心内容", "数值目标(若有)", "与房地产相关性", "原文URL"],
    [22, 22, 50, 18, 26, 36],
)

# 07 价格指数长周期
make_sheet(
    "07_价格指数_长周期",
    ["年月", "国统局70城_上海新房环比%", "国统局70城_上海二手环比%", "国统局70城_上海新房同比%", "国统局70城_上海二手同比%", "中指_上海综合", "易居_上海二手挂牌价", "中原上海领先指数", "贝壳/链家_上海二手成交均价(元/㎡)", "备注", "来源"],
    [10, 18, 18, 18, 18, 14, 18, 14, 22, 22, 22],
    notes=["注：长周期数据建议从 2003 年 1 月开始按月填充；缺失值留空"],
)

# 08 一二手成交量
make_sheet(
    "08_成交量_一二手",
    ["年月", "一手成交套数", "一手成交面积(万㎡)", "一手成交均价(元/㎡)", "二手成交套数", "二手成交面积(万㎡)", "二手成交均价(元/㎡)", "一二手合计套数", "同比一手%", "同比二手%", "来源"],
    [10, 14, 16, 16, 14, 16, 16, 14, 12, 12, 20],
)

# 09 成交价格段结构
make_sheet(
    "09_成交价格段结构",
    ["年份", "市场(一手/二手)", "总价段(万)", "成交套数", "成交面积(万㎡)", "成交均价(元/㎡)", "占比%", "来源"],
    [10, 14, 16, 14, 14, 16, 10, 22],
)

# 10 分区域成交
make_sheet(
    "10_成交分区域",
    ["年份", "区/商圈", "一手成交套数", "一手成交均价(元/㎡)", "二手成交套数", "二手成交均价(元/㎡)", "同比量%", "同比价%", "来源"],
    [10, 18, 14, 18, 14, 18, 10, 10, 22],
)

# 11 挂牌量
make_sheet(
    "11_挂牌量与议价",
    ["年月", "二手挂牌总量", "环比%", "议价空间%", "平均成交周期(天)", "新增挂牌", "下架/成交", "来源"],
    [10, 14, 10, 12, 18, 12, 12, 24],
)

# 12 新房开盘去化
make_sheet(
    "12_新房开盘去化",
    ["开盘日期", "项目名称", "区域/商圈", "认购套数", "推出套数", "去化率%", "备案均价(元/㎡)", "总价段(万)", "开发商", "备注", "来源"],
    [12, 28, 18, 12, 12, 10, 16, 14, 20, 24, 22],
)

# 13 新房备案均价
make_sheet(
    "13_新房备案均价",
    ["年月", "区/商圈", "新房备案均价(元/㎡)", "样本项目数", "同比%", "来源"],
    [10, 18, 18, 12, 10, 22],
)

# 14 土地市场
make_sheet(
    "14_土地市场",
    ["出让日期", "地块名称", "区域", "用地性质", "出让面积(㎡)", "建面(㎡)", "起拍楼面价(元/㎡)", "成交楼面价(元/㎡)", "溢价率%", "竞得人", "竞得人性质(央企/地方国企/民企/合资)", "来源"],
    [12, 36, 14, 16, 14, 14, 18, 18, 10, 24, 22, 22],
)

# 15 解禁潮（占位，本轮不填）
make_sheet(
    "15_解禁潮",
    ["项目名称", "区域", "开盘日期", "限售年限", "解禁日期", "可解禁套数", "建面(㎡)", "原备案均价(元/㎡)", "备注", "来源"],
    [28, 14, 12, 10, 12, 14, 14, 18, 24, 16],
    notes=["注：本轮使用内部数据补充；占位结构来自访谈记录提及的 28 楼盘 5892 套数据"],
)

# 16 商圈卡
make_sheet(
    "16_商圈卡",
    ["梯队", "商圈", "所属区", "历史脉络(古往今来)", "当前价格区间(元/㎡)", "代表楼盘", "在售/在建项目", "未来规划要点", "来源"],
    [10, 16, 12, 60, 18, 36, 36, 50, 22],
)

# 17 风貌别墅
make_sheet(
    "17_风貌别墅",
    ["风貌区", "存量套数(估)", "建筑年代", "保护等级", "代表楼盘", "近10年成交套数", "成交价区间(万元/套)", "单价(元/㎡)", "来源"],
    [22, 16, 14, 14, 36, 16, 22, 16, 22],
)

# 18 新规新盘四代住宅
make_sheet(
    "18_新规新盘四代",
    ["新规生效日期", "新规内容", "得房率提升", "容积率/层高/阳台", "装标变化", "代表项目", "客户体验差异", "来源"],
    [14, 36, 16, 22, 22, 28, 36, 22],
)

# 19 法拍
make_sheet(
    "19_法拍",
    ["年月", "上海法拍挂牌套数", "成交套数", "成交均价(元/㎡)", "对比市场均价折价率%", "来源"],
    [10, 16, 14, 18, 22, 22],
)

# 20 买家结构
make_sheet(
    "20_买家结构",
    ["年份", "买家类型(老沪/新沪/江浙沪/海归/外籍)", "占比%", "数据口径", "样本/项目", "来源"],
    [10, 28, 10, 28, 22, 22],
)

# 21 对标_国内
make_sheet(
    "21_对标_国内一线",
    ["指标", "上海", "北京", "深圳", "广州", "口径/年份", "来源"],
    [28, 14, 14, 14, 14, 22, 22],
)

# 22 对标_国际
make_sheet(
    "22_对标_国际",
    ["指标", "上海", "纽约", "伦敦", "东京", "香港", "新加坡", "口径/年份", "来源"],
    [28, 12, 12, 12, 12, 12, 12, 22, 22],
)

# 99 数据源
make_sheet(
    "99_数据源",
    ["编号", "数据点", "数据来源", "URL", "发布机构", "抓取日期", "口径说明", "备注"],
    [8, 36, 22, 50, 22, 12, 28, 22],
)

wb.save(OUT)
print(f"saved → {OUT}")
print(f"sheets: {wb.sheetnames}")
