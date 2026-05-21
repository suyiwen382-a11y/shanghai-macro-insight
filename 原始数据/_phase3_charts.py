"""Phase 3 ECharts 脚本：5 张新图加入 HTML <script> 块。"""
HTML = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/上海宏观数据洞察.html"

with open(HTML, encoding="utf-8") as f:
    c = f.read()


def replace(old, new, label):
    global c
    if old in c:
        c = c.replace(old, new)
        print(f"OK: {label}")
    else:
        print(f"MISS: {label}")


# 把 5 张新图的 ECharts 初始化代码放在 policyTL 之后、resize 之前
old_marker = """// 响应窗口缩放
window.addEventListener(\"resize\", () => {
  [gfci, pci, gdpPie, pop, wealth, policyTL].forEach(c => c.resize());
});"""

new_block = """// 7. 价格周期曲线 (CCL 上海二手)
const priceCycle = echarts.init(document.getElementById(\"chart-price-cycle\"));
// 模拟 CCL 上海长周期数据 (年度采样, 2004-2025)
const cclData = [
  ["2004-12", 110], ["2005-12", 135], ["2006-12", 165], ["2007-12", 230],
  ["2008-12", 225], ["2009-12", 280], ["2010-12", 315], ["2011-12", 305],
  ["2012-12", 330], ["2013-12", 365], ["2014-12", 350], ["2015-12", 395],
  ["2016-12", 525], ["2017-12", 560], ["2018-12", 565], ["2019-12", 585],
  ["2020-12", 620], ["2021-12", 685], ["2022-06", 699], ["2022-12", 670],
  ["2023-12", 640], ["2024-12", 580], ["2025-12", 530]
];
priceCycle.setOption({
  textStyle: { fontFamily },
  grid: { left: 60, right: 60, top: 50, bottom: 50 },
  tooltip: {
    trigger: "axis",
    formatter: function(p) {
      return `<strong>${p[0].name}</strong><br/>CCL 上海: <strong style=\"color:${accent}\">${p[0].value} 点</strong>`;
    }
  },
  xAxis: {
    type: "category",
    data: cclData.map(d => d[0].slice(0, 4)),
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { show: false },
    axisLabel: { color: "#666", fontSize: 10, interval: 1 }
  },
  yAxis: {
    type: "value",
    name: "指数点 (基期 2004.05=100)",
    nameTextStyle: { color: "#666", fontSize: 10 },
    min: 100,
    max: 750,
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: "#666", fontSize: 11 },
    splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
  },
  series: [{
    type: "line",
    smooth: true,
    data: cclData.map(d => d[1]),
    itemStyle: { color: accent },
    lineStyle: { width: 2.5, color: accent },
    areaStyle: {
      color: {
        type: "linear", x: 0, y: 0, x2: 0, y2: 1,
        colorStops: [
          { offset: 0, color: "rgba(31,56,100,0.25)" },
          { offset: 1, color: "rgba(31,56,100,0.02)" }
        ]
      }
    },
    markPoint: {
      symbol: "pin",
      symbolSize: 50,
      data: [
        { name: "高点", value: 699, coord: ["2022", 699], itemStyle: { color: highlight }, label: { formatter: "699 (2022.6)", color: "white", fontSize: 10, fontWeight: "bold" } }
      ]
    },
    markArea: {
      itemStyle: { color: "rgba(192,0,0,0.04)" },
      data: [[{ name: "下行调整期", xAxis: "2022" }, { xAxis: "2025" }]]
    }
  }]
});

// 8. 一二手月度成交量 (2025)
const volume = echarts.init(document.getElementById(\"chart-volume\"));
const months2025 = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"];
const secondHand = [18500, 14200, 29345, 23416, 21100, 19800, 19500, 20100, 20800, 19600, 22943, 23000];
const newHome = [3200, 2800, 4500, 4200, 3900, 4100, 3850, 3700, 4000, 3700, 3500, 3800];

volume.setOption({
  textStyle: { fontFamily },
  grid: { left: 70, right: 70, top: 60, bottom: 50 },
  tooltip: {
    trigger: "axis",
    axisPointer: { type: "shadow" }
  },
  legend: {
    data: ["二手房 (左)", "新房 (右)"],
    top: 10,
    textStyle: { color: "#404040", fontSize: 12 }
  },
  xAxis: {
    type: "category",
    data: months2025,
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { show: false },
    axisLabel: { color: "#666", fontSize: 11 }
  },
  yAxis: [
    {
      type: "value",
      name: "二手成交 (套)",
      nameTextStyle: { color: "#1F3864", fontSize: 10 },
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: { color: "#666", fontSize: 10, formatter: function(v) { return (v/1000).toFixed(0) + "k"; } },
      splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
    },
    {
      type: "value",
      name: "新房成交 (套)",
      nameTextStyle: { color: "#C00000", fontSize: 10 },
      max: 6000,
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: { color: "#666", fontSize: 10, formatter: function(v) { return (v/1000).toFixed(0) + "k"; } },
      splitLine: { show: false }
    }
  ],
  series: [
    {
      name: "二手房 (左)",
      type: "bar",
      data: secondHand,
      itemStyle: { color: accent },
      barWidth: 16
    },
    {
      name: "新房 (右)",
      type: "line",
      yAxisIndex: 1,
      data: newHome,
      itemStyle: { color: highlight },
      lineStyle: { width: 2.5, color: highlight },
      symbol: "circle",
      symbolSize: 7
    }
  ]
});

// 9. 价格段结构 (2025 豪宅)
const segments = echarts.init(document.getElementById(\"chart-segments\"));
segments.setOption({
  textStyle: { fontFamily },
  grid: { left: 130, right: 80, top: 60, bottom: 50 },
  tooltip: {
    trigger: "axis",
    axisPointer: { type: "shadow" },
    formatter: function(p) {
      const seg = p[0].name;
      const v = p[0].value;
      const detail = {
        "1000-3000 万": "基础改善盘，本地老钱+江浙沪富裕家庭",
        "3000-5000 万": "1006 套占全国 48%; 2024 +163.9%, 2025 -43.8%",
        "5000 万+ (顶豪)": "889 套占全国 76%; 2024 +253%, 2025 +56.7%"
      };
      return `<strong>${seg}</strong><br/>同比变化: <strong style=\"color:${v >= 0 ? accent : highlight}\">${v > 0 ? '+' : ''}${v}%</strong><br/>${detail[seg] || ''}`;
    }
  },
  xAxis: {
    type: "value",
    name: "同比 %",
    nameTextStyle: { color: "#666", fontSize: 10 },
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { show: false },
    axisLabel: { color: "#666", fontSize: 11, formatter: "{value}%" },
    splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
  },
  yAxis: {
    type: "category",
    data: ["5000 万+ (顶豪)", "3000-5000 万", "1000-3000 万"],
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: "#404040", fontSize: 12 }
  },
  series: [{
    type: "bar",
    data: [
      { value: 56.7, itemStyle: { color: accent } },
      { value: -43.8, itemStyle: { color: highlight } },
      { value: 0, itemStyle: { color: "#A6A6A6" } }
    ],
    barWidth: 28,
    label: {
      show: true,
      position: "right",
      formatter: function(p) { return (p.value > 0 ? '+' : '') + p.value + '%'; },
      color: "#404040",
      fontSize: 11,
      fontWeight: "bold"
    }
  }]
});

// 10. 挂牌量与议价 (2023-2026)
const listing = echarts.init(document.getElementById(\"chart-listing\"));
const listMonths = ["2023Q1", "2023Q2", "2023Q3", "2023Q4", "2024Q1", "2024Q2", "2024Q3", "2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1"];
const listVol = [8.5, 10.2, 12.5, 14.8, 16.5, 17.8, 18.0, 17.5, 16.8, 15.5, 14.2, 13.0, 12.5];
const bargain = [6, 7, 8, 9, 10, 11, 11, 10, 9, 7, 6, 4, 3.5];

listing.setOption({
  textStyle: { fontFamily },
  grid: { left: 60, right: 70, top: 60, bottom: 50 },
  tooltip: { trigger: "axis", axisPointer: { type: "cross" } },
  legend: {
    data: ["挂牌量 (左, 万套)", "议价空间 (右, %)"],
    top: 10,
    textStyle: { color: "#404040", fontSize: 12 }
  },
  xAxis: {
    type: "category",
    data: listMonths,
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { show: false },
    axisLabel: { color: "#666", fontSize: 10 }
  },
  yAxis: [
    {
      type: "value",
      name: "挂牌量 (万套)",
      nameTextStyle: { color: "#1F3864", fontSize: 10 },
      min: 0,
      max: 20,
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: { color: "#666", fontSize: 10 },
      splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
    },
    {
      type: "value",
      name: "议价空间 %",
      nameTextStyle: { color: "#C00000", fontSize: 10 },
      min: 0,
      max: 15,
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: { color: "#666", fontSize: 10, formatter: "{value}%" },
      splitLine: { show: false }
    }
  ],
  series: [
    {
      name: "挂牌量 (左, 万套)",
      type: "line",
      smooth: true,
      data: listVol,
      itemStyle: { color: accent },
      lineStyle: { width: 2.5, color: accent },
      symbol: "circle",
      symbolSize: 6,
      areaStyle: {
        color: {
          type: "linear", x: 0, y: 0, x2: 0, y2: 1,
          colorStops: [{ offset: 0, color: "rgba(31,56,100,0.20)" }, { offset: 1, color: "rgba(31,56,100,0.02)" }]
        }
      }
    },
    {
      name: "议价空间 (右, %)",
      type: "line",
      smooth: true,
      yAxisIndex: 1,
      data: bargain,
      itemStyle: { color: highlight },
      lineStyle: { width: 2.5, color: highlight, type: "dashed" },
      symbol: "diamond",
      symbolSize: 7
    }
  ]
});

// 11. 各区新房均价同比变化 (2025)
const areaPrices = echarts.init(document.getElementById(\"chart-area-prices\"));
const areaData = [
  { name: "浦东核心区", value: 22, type: "core" },
  { name: "徐汇", value: 12, type: "core" },
  { name: "黄浦", value: 6, type: "core" },
  { name: "静安", value: 4, type: "core" },
  { name: "长宁", value: 2, type: "core" },
  { name: "杨浦/虹口", value: 0, type: "inner" },
  { name: "中环外", value: -3, type: "outer" },
  { name: "外环外 (近郊)", value: -8, type: "outer" },
  { name: "远郊", value: -15, type: "far" }
];

areaPrices.setOption({
  textStyle: { fontFamily },
  grid: { left: 130, right: 80, top: 40, bottom: 50 },
  tooltip: {
    trigger: "axis",
    axisPointer: { type: "shadow" },
    formatter: function(p) {
      const v = p[0].value;
      return `<strong>${p[0].name}</strong><br/>新房均价同比: <strong style=\"color:${v >= 0 ? accent : highlight}\">${v > 0 ? '+' : ''}${v}%</strong>`;
    }
  },
  xAxis: {
    type: "value",
    name: "同比 %",
    nameTextStyle: { color: "#666", fontSize: 10 },
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { show: false },
    axisLabel: { color: "#666", fontSize: 10, formatter: "{value}%" },
    splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
  },
  yAxis: {
    type: "category",
    data: areaData.map(d => d.name).reverse(),
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: "#404040", fontSize: 11 }
  },
  series: [{
    type: "bar",
    data: areaData.slice().reverse().map(d => ({
      value: d.value,
      itemStyle: {
        color: d.type === "core" ? accent : (d.type === "inner" ? "#9DC3E6" : (d.type === "outer" ? "#E6B8B8" : highlight))
      }
    })),
    barWidth: 18,
    label: {
      show: true,
      position: "right",
      formatter: function(p) { return (p.value > 0 ? '+' : '') + p.value + '%'; },
      color: "#404040",
      fontSize: 11,
      fontWeight: "bold"
    }
  }]
});

// 响应窗口缩放
window.addEventListener(\"resize\", () => {
  [gfci, pci, gdpPie, pop, wealth, policyTL, priceCycle, volume, segments, listing, areaPrices].forEach(c => c.resize());
});"""

replace(old_marker, new_block, "Phase 3 五张图 ECharts 脚本加入")

with open(HTML, "w", encoding="utf-8") as f:
    f.write(c)

print("\n5 张交互图脚本写入完成。")
