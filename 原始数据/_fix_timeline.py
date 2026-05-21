"""Fix policy timeline chart - use timestamps + standard custom series pattern."""
import re

HTML = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/上海宏观数据洞察.html"

with open(HTML, encoding="utf-8") as f:
    content = f.read()

old_block = """// 6. 政策时间轴
const policyTL = echarts.init(document.getElementById("chart-policy-timeline"));
const phaseColors = {
  p1: "#A9D18E",  // 早期调控
  p2: "#9DC3E6",  // 限购+房产税
  p3: "#C00000",  // 限价倒挂
  p4: "#1F3864"   // 全面松绑
};
const phases = [
  { name: "阶段四 · 全面松绑", phase: "p4", start: "2024-09-29", end: "2026-04-30", desc: "从压制需求转向释放流动性" },
  { name: "阶段三 · 限价倒挂期", phase: "p3", start: "2016-03-01", end: "2024-09-28", desc: "限价+积分摇号+打新红利" },
  { name: "阶段二 · 限购+房产税", phase: "p2", start: "2011-01-31", end: "2016-02-29", desc: "上海+重庆首批房产税试点" },
  { name: "阶段一 · 早期调控", phase: "p1", start: "2003-06-01", end: "2011-01-30", desc: "国八条+国十条全国性调控" }
];
const events = [
  { date: "2005-03-26", label: "国八条", desc: "国务院《关于切实稳定住房价格的通知》" },
  { date: "2010-04-15", label: "国十条", desc: "首次推出限贷+限购" },
  { date: "2011-01-28", label: "房产税试点", desc: "沪+渝首批房产税试点城市" },
  { date: "2011-01-31", label: "限购落地", desc: "上海正式实施住房限购令" },
  { date: "2016-03-25", label: "沪九条", desc: "限购升级 认购+认贷" },
  { date: "2017-03-01", label: "限价启动", desc: "新房备案价指导价制度" },
  { date: "2021-02-06", label: "积分摇号", desc: "沪十条+新房积分摇号制度" },
  { date: "2023-07-01", label: "海泰北外滩", desc: "核心区高端突破区域限价 17 万元/㎡" },
  { date: "2024-09-29", label: "沪七条", desc: "限购+信贷+税收 7 条松绑" },
  { date: "2024-12-01", label: "取消普宅", desc: "普通/非普通住房标准取消" },
  { date: "2025-08-25", label: "沪六条", desc: "外环外不限套 公积金作首付" },
  { date: "2026-02-26", label: "新沪七条", desc: "外环内非沪籍 3 年→1 年" }
];

policyTL.setOption({
  textStyle: { fontFamily },
  grid: { left: 130, right: 60, top: 90, bottom: 50 },
  tooltip: {
    trigger: "item",
    formatter: function(p) {
      if (p.seriesType === "custom") {
        const d = phases[p.dataIndex];
        return `<strong>${d.name}</strong><br/>${d.start.slice(0,7)} ~ ${d.end.slice(0,7)}<br/>${d.desc}`;
      } else {
        const e = events[p.dataIndex];
        return `<strong>${e.label}</strong> <span style="color:${muted}">${e.date}</span><br/>${e.desc}`;
      }
    }
  },
  xAxis: {
    type: "time",
    min: "2003-01-01",
    max: "2027-01-01",
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { lineStyle: { color: "#d9d9d9" } },
    axisLabel: { color: "#666", fontSize: 11, formatter: function(v){ return new Date(v).getFullYear(); } },
    splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
  },
  yAxis: {
    type: "category",
    data: phases.map(p => p.name),
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: "#404040", fontSize: 12 }
  },
  series: [
    {
      name: "阶段",
      type: "custom",
      renderItem: function(params, api) {
        const start = api.coord([api.value(1), api.value(0)]);
        const end = api.coord([api.value(2), api.value(0)]);
        const height = api.size([0, 1])[1] * 0.5;
        return {
          type: "rect",
          shape: {
            x: start[0],
            y: start[1] - height / 2,
            width: end[0] - start[0],
            height: height
          },
          style: { fill: api.value(3), opacity: 0.85 }
        };
      },
      encode: { x: [1, 2], y: 0 },
      data: phases.map((p, i) => [i, p.start, p.end, phaseColors[p.phase]])
    },
    {
      name: "关键政策",
      type: "scatter",
      coordinateSystem: "cartesian2d",
      symbol: "pin",
      symbolSize: 18,
      symbolOffset: [0, -40],
      itemStyle: { color: highlight, borderColor: "white", borderWidth: 1.5 },
      label: {
        show: true,
        position: "top",
        formatter: function(p) { return events[p.dataIndex].label; },
        color: ink,
        fontSize: 10,
        fontWeight: "bold",
        offset: [0, -42],
        rotate: 25
      },
      data: events.map((e, i) => {
        // pin events onto their corresponding phase row
        let phaseIdx = 3; // p1 default
        const d = new Date(e.date);
        if (d >= new Date("2024-09-29")) phaseIdx = 0;
        else if (d >= new Date("2016-03-01")) phaseIdx = 1;
        else if (d >= new Date("2011-01-31")) phaseIdx = 2;
        return [e.date, phases[phaseIdx].name];
      })
    }
  ]
});

// 响应窗口缩放
window.addEventListener("resize", () => {
  [gfci, pci, gdpPie, pop, wealth, policyTL].forEach(c => c.resize());
});"""

new_block = """// 6. 政策时间轴 (修复版: 使用 timestamps + 标准 custom series 模式)
const policyTL = echarts.init(document.getElementById("chart-policy-timeline"));
const phaseColors = {
  p1: "#A9D18E",
  p2: "#9DC3E6",
  p3: "#C00000",
  p4: "#1F3864"
};
const phases = [
  { name: "阶段四 · 全面松绑", phase: "p4", start: "2024-09-29", end: "2026-04-30", desc: "从压制需求转向释放流动性" },
  { name: "阶段三 · 限价倒挂期", phase: "p3", start: "2016-03-01", end: "2024-09-28", desc: "限价+积分摇号+打新红利" },
  { name: "阶段二 · 限购+房产税", phase: "p2", start: "2011-01-31", end: "2016-02-29", desc: "上海+重庆首批房产税试点" },
  { name: "阶段一 · 早期调控", phase: "p1", start: "2003-06-01", end: "2011-01-30", desc: "国八条+国十条全国性调控" }
];
const events = [
  { date: "2005-03-26", label: "国八条", desc: "国务院《关于切实稳定住房价格的通知》" },
  { date: "2010-04-15", label: "国十条", desc: "首次推出限贷+限购" },
  { date: "2011-01-28", label: "房产税试点", desc: "沪+渝首批房产税试点城市" },
  { date: "2011-01-31", label: "限购落地", desc: "上海正式实施住房限购令" },
  { date: "2016-03-25", label: "沪九条", desc: "限购升级 认购+认贷" },
  { date: "2017-03-01", label: "限价启动", desc: "新房备案价指导价制度" },
  { date: "2021-02-06", label: "积分摇号", desc: "沪十条+新房积分摇号制度" },
  { date: "2023-07-01", label: "海泰北外滩", desc: "核心区高端突破区域限价 17 万元/㎡" },
  { date: "2024-09-29", label: "沪七条", desc: "限购+信贷+税收 7 条松绑" },
  { date: "2024-12-01", label: "取消普宅", desc: "普通/非普通住房标准取消" },
  { date: "2025-08-25", label: "沪六条", desc: "外环外不限套 公积金作首付" },
  { date: "2026-02-26", label: "新沪七条", desc: "外环内非沪籍 3 年→1 年" }
];

// 关键修复: 把日期字符串转成 timestamp; 把 color 放到 itemStyle 通过 dataIndex 取
const phaseTimestamps = phases.map((p, i) => [
  i,
  new Date(p.start).getTime(),
  new Date(p.end).getTime(),
  phaseColors[p.phase]
]);

policyTL.setOption({
  textStyle: { fontFamily },
  grid: { left: 140, right: 60, top: 100, bottom: 50 },
  tooltip: {
    trigger: "item",
    formatter: function(p) {
      if (p.seriesType === "custom") {
        const d = phases[p.dataIndex];
        return `<strong>${d.name}</strong><br/>${d.start.slice(0,7)} ~ ${d.end.slice(0,7)}<br/>${d.desc}`;
      } else if (p.seriesType === "scatter") {
        const e = events[p.dataIndex];
        return `<strong>${e.label}</strong> <span style="color:${muted}">${e.date}</span><br/>${e.desc}`;
      }
    }
  },
  xAxis: {
    type: "time",
    min: new Date("2003-01-01").getTime(),
    max: new Date("2027-01-01").getTime(),
    axisLine: { lineStyle: { color: "#d9d9d9" } },
    axisTick: { lineStyle: { color: "#d9d9d9" } },
    axisLabel: {
      color: "#666",
      fontSize: 11,
      formatter: function(v){ return new Date(v).getFullYear(); }
    },
    splitLine: { lineStyle: { color: "#f0f0f0", type: "dashed" } }
  },
  yAxis: {
    type: "category",
    data: phases.map(p => p.name),
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: "#404040", fontSize: 12 }
  },
  series: [
    {
      name: "阶段",
      type: "custom",
      renderItem: function(params, api) {
        const categoryIdx = api.value(0);
        const start = api.coord([api.value(1), categoryIdx]);
        const end = api.coord([api.value(2), categoryIdx]);
        const height = api.size([0, 1])[1] * 0.55;
        const color = api.value(3);
        return {
          type: "rect",
          shape: {
            x: start[0],
            y: start[1] - height / 2,
            width: Math.max(end[0] - start[0], 2),
            height: height
          },
          style: {
            fill: color,
            opacity: 0.88
          }
        };
      },
      encode: { x: [1, 2], y: 0 },
      data: phaseTimestamps
    },
    {
      name: "关键政策",
      type: "scatter",
      symbol: "pin",
      symbolSize: 22,
      symbolOffset: [0, -2],
      itemStyle: { color: highlight, borderColor: "white", borderWidth: 1.5, shadowBlur: 4, shadowColor: "rgba(0,0,0,0.2)" },
      label: {
        show: true,
        position: "top",
        formatter: function(p) { return events[p.dataIndex].label; },
        color: ink,
        fontSize: 10,
        fontWeight: "bold",
        distance: 8,
        rotate: 30,
        align: "left"
      },
      data: events.map((e, i) => {
        let phaseIdx = 3;
        const d = new Date(e.date);
        if (d >= new Date("2024-09-29")) phaseIdx = 0;
        else if (d >= new Date("2016-03-01")) phaseIdx = 1;
        else if (d >= new Date("2011-01-31")) phaseIdx = 2;
        return [new Date(e.date).getTime(), phases[phaseIdx].name];
      }),
      z: 10
    }
  ]
});

// 响应窗口缩放
window.addEventListener("resize", () => {
  [gfci, pci, gdpPie, pop, wealth, policyTL].forEach(c => c.resize());
});"""

if old_block in content:
    content = content.replace(old_block, new_block)
    with open(HTML, "w", encoding="utf-8") as f:
        f.write(content)
    print("OK: policy timeline chart fixed")
else:
    print("FAIL: old_block not matched")
    idx = content.find("// 6. 政策时间轴")
    print(f"marker at: {idx}")
