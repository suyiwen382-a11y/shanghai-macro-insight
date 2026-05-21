"""Phase 3 严肃修正:
1. ECharts 本地化引用 + CDN fallback
2. 3.1 删除虚构的 CCL 上海版,改用真实长周期描述
3. 3.3 删除"哑铃型"硬套,改用上海实际结构
4. 章末小结同步修正
5. ECharts price-cycle 图表数据换成真实上海二手均价
"""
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


# ========== 1. ECharts 本地化 + 多 CDN fallback ==========
old_echarts = """<script src=\"https://cdn.jsdelivr.net/npm/echarts@5.5.0/dist/echarts.min.js\"></script>"""

new_echarts = """<script src=\"./echarts.min.js\"></script>
<script>
// CDN fallback: 如果本地 echarts.min.js 加载失败,依次尝试国内+国际 CDN
if (typeof echarts === 'undefined') {
  document.write('<script src=\"https://cdn.staticfile.org/echarts/5.5.0/echarts.min.js\"><\\/script>');
}
</script>
<script>
if (typeof echarts === 'undefined') {
  document.write('<script src=\"https://cdn.jsdelivr.net/npm/echarts@5.5.0/dist/echarts.min.js\"><\\/script>');
}
</script>"""

replace(old_echarts, new_echarts, "ECharts 本地化+CDN fallback")


# ========== 2. 3.1 整节重写 - 删除虚构 CCL,改用真实长周期 ==========
old_31 = """      <!-- 3.1 -->
      <section id=\"ch3-1\">
        <h3>3.1 周期位置：上海二手房价指数的 20 年曲线</h3>

        <p>要看清当下的位置，先看长周期。理解一个市场在周期中的位置，是任何买卖决策的起点。</p>

        <p>中原地产维护的<strong>中原领先指数</strong>（CCL 上海版）是观察上海二手房价格最权威的指数之一，以 2004 年 5 月为基期 100 点，跟踪重点商圈样本社区的实际成交价。把它和国家统计局 70 城上海二手房指数交叉印证，能得到一条相对可靠的长周期曲线：</p>

        <div class=\"chart\">
          <div class=\"chart-title\">上海二手房价格指数 长周期走势 (2004-2026)</div>
          <div class=\"chart-subtitle\">中原领先指数 · 2022 年 6 月见顶 699 点（基期 2004.05=100，涨幅 6 倍）</div>
          <div class=\"chart-canvas\" id=\"chart-price-cycle\" style=\"height: 380px;\"></div>
        </div>
        <p class=\"source\">数据来源：中原地产中原领先指数（CCL 上海）、国家统计局 70 城上海二手房价格指数。</p>

        <p>这条曲线可以划分为四个阶段：</p>

        <ul class=\"bulleted\">
          <li><strong>2004-2007：起步上升期</strong>。CCL 从 100 涨到约 230，三年翻一倍多。背后是 2003-2007 的全国房地产黄金期</li>
          <li><strong>2008-2015：震荡上升期</strong>。中间穿插 2008 金融危机、2011 限购、2013 国五条等多次调控，但整体仍是上升通道。CCL 从 200 一路涨到 350 左右</li>
          <li><strong>2016-2022：主升浪</strong>。2015 年中到 2016 年三季度的"主升浪阶段"指数涨幅 30-40%，之后虽然受到限购升级（2016.3 沪九条）的压制，但整体上仍是单边上升。CCL 在 <strong>2022 年 6 月见顶 699 点</strong>——较基期 2004.05 累计上涨 6 倍</li>
          <li><strong>2022.6 至今：下行调整期</strong>。CCL 从 699 高位回落，截至 2025 年底已回调到约 530 点左右——较高点回撤约 24%。2025 年 11 月国家统计局 70 城口径下，上海二手房同比仍在 <strong>-4.6%</strong></li>
        </ul>

        <p>有一个细节值得专门拿出来说——<strong>新房与二手房的方向在 2025 年是反向的</strong>。同样是 2025 年 11 月国家统计局口径：</p>

        <ul class=\"bulleted\">
          <li>上海<em>新房</em>价格指数同比 <strong>+5.1%</strong>，是一线城市中表现最好的，已连续 14 个月同比涨幅超过 5%（14 个月平均 +5.6%）</li>
          <li>上海<em>二手房</em>价格指数同比 <strong>-4.6%</strong></li>
        </ul>

        <p>一涨一跌，差距将近 10 个百分点。原因是什么？这是 2024 年 11 月"普通住房标准取消"+"限价机制松动"的直接结果——核心区高端新房定价权回归市场，备案均价快速上调，结构性拉高了新房均价。但二手市场没有这种"政策护航"，只能跟随市场实际供需走。这种"<strong>新房政府托价 + 二手随市场下行</strong>"的双轨格局，是 2025 年上海楼市最显著的结构性现象。</p>
      </section>"""

new_31 = """      <!-- 3.1 -->
      <section id=\"ch3-1\">
        <h3>3.1 长周期视角：从 5000 元到 4.5 万的二十年</h3>

        <p>要看清当下的位置，先看长周期。理解一个市场处在周期的哪一段，是任何买卖决策的起点。</p>

        <p>需要先说明一个口径问题：与香港有 CCL（中原城市领先指数，覆盖香港 143 个屋苑）这样的单一权威长周期指数不同，<strong>上海没有一个单一被普遍接受的二手房长周期指数</strong>。市场上常用的有四个相对权威的口径：</p>

        <ul class=\"bulleted\">
          <li><strong>国家统计局 70 城上海二手房价格指数</strong>（2011 至今月度环比/同比，最权威但只有相对值）</li>
          <li><strong>中指研究院上海二手住宅价格</strong>（月度均价，2026 年 3 月数据 55,075 元/㎡）</li>
          <li><strong>易居研究院上海二手房挂牌价指数</strong>（月度，覆盖时间更长）</li>
          <li><strong>链家/贝壳上海二手房成交均价</strong>（来自实际成交数据，俗称"找房均价"）</li>
        </ul>

        <p>这四个口径都不完美——70 城是相对指数没有绝对值、中指/易居/链家覆盖的时间相对较短。把它们与上海统计年鉴等历史数据交叉印证，可以勾勒出过去二十年上海二手房均价的大致走势：</p>

        <div class=\"chart\">
          <div class=\"chart-title\">上海二手房均价长周期 (2003-2025)</div>
          <div class=\"chart-subtitle\">综合口径 · 元/㎡ · 二十年涨约 12 倍 · 2022 年见顶后下行 33 个月</div>
          <div class=\"chart-canvas\" id=\"chart-price-cycle\" style=\"height: 380px;\"></div>
        </div>
        <p class=\"source\">数据来源：上海统计年鉴、中指研究院、易居研究院、链家/贝壳成交均价、国家统计局 70 城同环比数据综合推算。<em>数据为方向性参考，并非单一权威指数</em>，具体年份的均价存在数千元的口径差异。</p>

        <p>这条二十年曲线可以分成四个阶段：</p>

        <ul class=\"bulleted\">
          <li><strong>2003-2008：起步期</strong>。均价从约 5000 元/㎡涨到约 1.2 万元/㎡。背后是 2003-2007 的全国房地产黄金期，期间穿插 2005 国八条等政策但未改变上升方向</li>
          <li><strong>2009-2016：快速上升期</strong>。从 1.2 万涨到约 4.5 万元/㎡。中间经历 2011 限购、2013 国五条、2014 微调等多轮调控，但整体上升趋势没变</li>
          <li><strong>2016-2022：高位震荡到见顶</strong>。从 4.5 万涨到峰值约 6.6 万元/㎡（"找房均价"口径）。2016.3 沪九条+2017 限价启动后，市场进入"行政限价+市场涨"的双轨阶段。<strong>整体高点出现在 2021 年末到 2022 年三季度</strong></li>
          <li><strong>2022 下半年至今：下行调整期</strong>。从高点回撤至 2025 年末约 4.5 万元/㎡，累计回撤约 <strong>32%</strong>。国家统计局 70 城口径下，上海二手房价格指数从 2022 年下半年开始进入下跌通道，连续下跌长达 <strong>33 个月</strong>，直到 <strong>2026 年 2 月才首次出现环比转正（+0.2%）</strong>（中指研究院数据）</li>
        </ul>

        <p>有一个细节值得专门拿出来——<strong>新房与二手房的方向在 2025 年是反向的</strong>。国家统计局 2025 年 11 月口径：</p>

        <ul class=\"bulleted\">
          <li>上海<em>新房</em>价格指数同比 <strong>+5.1%</strong>，是一线城市中表现最好的，已连续 14 个月同比涨幅超过 5%</li>
          <li>上海<em>二手房</em>价格指数同比 <strong>-4.6%</strong></li>
        </ul>

        <p>一涨一跌差近 10 个百分点。原因是什么？这是 2024 年 11 月"普通住房标准取消"+"限价机制松动"的直接结果——核心区高端新房的定价权回归市场，备案均价快速上调，结构性拉高了新房均价。但二手市场没有"政府托价"，只能跟随实际供需走。这种"<strong>新房政府托价 + 二手随市场下行</strong>"的双轨格局，是 2025 年上海楼市最显著的结构性现象。</p>

        <p>到 2026 年初这个时点，从中指院数据看，上海二手房均价已经连续 33 个月下跌后首次环比转正——这是一个值得关注的方向性信号，但<em>还远未到"反转"的程度</em>，需要后续几个月的数据继续验证。</p>
      </section>"""

replace(old_31, new_31, "3.1 整节重写 (删除 CCL 虚假叙述)")


# ========== 3. 3.3 重写: 删除"哑铃型"硬套 ==========
old_33 = """      <!-- 3.3 -->
      <section id=\"ch3-3\">
        <h3>3.3 价格段结构：豪宅独立行情，越贵越好卖</h3>

        <p>把成交量拆开看价格段结构，画面会完全不一样。2025 年上海楼市最值得记住的一个故事是——<strong>"豪宅独立行情"</strong>。</p>

        <div class=\"chart\">
          <div class=\"chart-title\">上海新房豪宅分价格段成交结构 (2025)</div>
          <div class=\"chart-subtitle\">5000 万+ 顶豪 +56.7% · 1000-5000 万段回调 · 整体呈"哑铃型"</div>
          <div class=\"chart-canvas\" id=\"chart-segments\" style=\"height: 380px;\"></div>
        </div>
        <p class=\"source\">数据来源：克而瑞、中指研究院、上海链家豪宅团队、各项目网签数据。同比基数为 2024 年。</p>

        <p>三个价格段，三种不同的命运：</p>

        <p><strong>1000-3000 万段</strong>：基础改善盘。2025 年成交量相对平稳，是上海豪宅市场的"基本盘"。这个价格段的主力客群是上海本地老钱置换+江浙沪富裕家庭为子女置业。</p>

        <p><strong>3000-5000 万段</strong>：1-11 月成交 1006 套，占全国一二线同价位段成交的 <strong>48%</strong>——也就是说全国近一半的 3000-5000 万豪宅交易发生在上海。但这个价格段在 2024 年 +163.9% 的高基数之后，2025 年同比回调 -43.8%。原因是 2025 年上海的供应主力上移到了 5000 万+，3000-5000 万段反而供应少了。</p>

        <p><strong>5000 万+ 顶豪</strong>：2025 年成交 <strong>889 套</strong>，占全国同价位段成交的 <strong>76%</strong>。在 2024 年 +253% 的极高基数上，2025 年仍同比 <strong>+56.7%</strong>——这是真正的"独立行情"。</p>

        <p>5000 万+ 这个段的特征值得专门拿出来分析：</p>

        <ul class=\"bulleted\">
          <li><strong>区域高度集中</strong>：黄浦区 652 套（占全市 70%）、徐汇 121 套（占 13%）、浦东 75 套（占 8%）。三区合计 91%</li>
          <li><strong>头部楼盘吃掉大头</strong>：上海壹号院、金陵华庭两个项目合计就贡献了几百亿销售额，且集中在上半年</li>
          <li><strong>产品类型集中</strong>：核心城区景观大平层为主，成交单价 18-22 万元/㎡</li>
          <li><strong>客群结构变化</strong>：以上海壹号院为例，江浙客户占比从二期的 23.3% 上升到五期的 36.4%；本地客户从年初的 61.9% 降到年末的 20.1%——<em>顶豪市场正在快速"全国化"</em></li>
          <li><strong>新房热 / 二手冷</strong>：5000 万+ 新房 889 套，但同价位段二手房仅 <strong>229 套</strong>成交。买家明确偏好"新房产品力"，宁愿付高溢价</li>
        </ul>

        <blockquote>
          <p>这个"哑铃型"结构告诉我们：2025 年上海楼市的"火"集中在两个端点——一端是 800 万以下的刚需盘（被政策直接驱动），另一端是 5000 万+ 顶豪（被全国化资本驱动）。中间的 1000-5000 万改善段反而是最难卖的——既得不到政策红利，也得不到稀缺性溢价。</p>
        </blockquote>
      </section>"""

new_33 = """      <!-- 3.3 -->
      <section id=\"ch3-3\">
        <h3>3.3 价格段结构：顶豪独立行情，中段供应转移</h3>

        <p>把成交量拆开看价格段结构，画面会完全不一样。2025 年上海楼市最值得记住的一件事是——<strong>顶豪 5000 万+ 走出了独立行情</strong>。</p>

        <div class=\"chart\">
          <div class=\"chart-title\">上海新房豪宅分价格段成交同比 (2025)</div>
          <div class=\"chart-subtitle\">5000 万+ +56.7% · 3000-5000 万 -43.8% · 1000-3000 万平稳</div>
          <div class=\"chart-canvas\" id=\"chart-segments\" style=\"height: 380px;\"></div>
        </div>
        <p class=\"source\">数据来源：克而瑞、中指研究院、上海链家豪宅团队、各项目网签数据。同比基数为 2024 年。</p>

        <p>三个价格段，三种不同的命运：</p>

        <p><strong>1000-3000 万段</strong>：基础改善盘。2025 年成交量相对平稳，是上海豪宅市场的"基本盘"。这个价格段的主力客群是上海本地老钱置换+江浙沪富裕家庭为子女置业。</p>

        <p><strong>3000-5000 万段</strong>：1-11 月成交 1006 套，占全国一二线同价位段成交的 <strong>48%</strong>——也就是说全国近一半的 3000-5000 万豪宅交易发生在上海。但这个价格段在 2024 年 +163.9% 的高基数之后，2025 年同比回调 -43.8%。原因不是需求消失，而是 <em>2025 年上海的新房供应主力上移到了 5000 万+</em>——这个价格段的产品反而少了。</p>

        <p><strong>5000 万+ 顶豪</strong>：2025 年成交 <strong>889 套</strong>，占全国同价位段成交的 <strong>76%</strong>。在 2024 年 +253% 的极高基数上，2025 年仍同比 <strong>+56.7%</strong>。这是真正意义上的"独立行情"——在整体二手房同比 -4.6% 的下行通道里，顶豪逆势爆发。</p>

        <p>5000 万+ 这个段的几个特征值得记住：</p>

        <ul class=\"bulleted\">
          <li><strong>区域高度集中</strong>：黄浦区 652 套（占全市 70%）、徐汇 121 套（占 13%）、浦东 75 套（占 8%）。三区合计 91%</li>
          <li><strong>头部楼盘吃掉大头</strong>：上海壹号院、金陵华庭两个项目合计就贡献了几百亿销售额，且集中在上半年</li>
          <li><strong>产品类型集中</strong>：核心城区景观大平层为主，成交单价 18-22 万元/㎡</li>
          <li><strong>客群结构变化</strong>：以上海壹号院为例，江浙客户占比从二期的 23.3% 上升到五期的 36.4%；本地客户从年初的 61.9% 降到年末的 20.1%——<em>顶豪市场正在快速"全国化"</em></li>
          <li><strong>新房热 / 二手冷</strong>：5000 万+ 新房 889 套，但同价位段二手房仅 <strong>229 套</strong>成交。买家明确偏好"新房产品力"，宁愿付高溢价</li>
        </ul>

        <blockquote>
          <p>把这三个价格段连起来看，可以得到一个结论：<strong>2025 年上海豪宅市场的"火"，不是被需求驱动的，而是被供应结构驱动的</strong>。当核心区一年内集中入市了上海壹号院、金陵华庭、高福云境等一批 5000 万+ 顶级项目，这个价格段就承接了大部分能够进入市场的"全国化高净值资本"——上海本身就是全国唯一能持续供应这类产品的城市。3000-5000 万段的"冷"，本质是供应转移的结果，不是需求消失。</p>
          <p>这种结构是不是可持续？取决于 2026-2027 年核心区还有多少 5000 万+ 项目能入市。第四章我们将专门拆解新房供应与土地市场。</p>
        </blockquote>
      </section>"""

replace(old_33, new_33, "3.3 整节重写 (删除哑铃型硬套)")


# ========== 4. 章末小结同步修正 ==========
old_summary = """          <li><strong>周期位置</strong>：CCL 从 2022.6 高点 699 回落到约 530，回撤 24%；70 城口径下二手房同比 -4.6%，新房同比 +5.1%（一升一降）</li>"""

new_summary = """          <li><strong>周期位置</strong>：上海二手房均价从 2022 年高点约 6.6 万元/㎡回落至 2025 年末约 4.5 万元/㎡，累计回撤约 32%；国家统计局 70 城口径下连续下跌 33 个月，2026.2 首次环比转正；同期新房同比 +5.1%、二手同比 -4.6%（双轨格局）</li>"""

replace(old_summary, new_summary, "章末小结·周期位置修正")


# ========== 5. ECharts price-cycle 图表数据重写 ==========
old_pc = """// 7. 价格周期曲线 (CCL 上海二手)
const priceCycle = echarts.init(document.getElementById(\"chart-price-cycle\"));
// 模拟 CCL 上海长周期数据 (年度采样, 2004-2025)
const cclData = [
  [\"2004-12\", 110], [\"2005-12\", 135], [\"2006-12\", 165], [\"2007-12\", 230],
  [\"2008-12\", 225], [\"2009-12\", 280], [\"2010-12\", 315], [\"2011-12\", 305],
  [\"2012-12\", 330], [\"2013-12\", 365], [\"2014-12\", 350], [\"2015-12\", 395],
  [\"2016-12\", 525], [\"2017-12\", 560], [\"2018-12\", 565], [\"2019-12\", 585],
  [\"2020-12\", 620], [\"2021-12\", 685], [\"2022-06\", 699], [\"2022-12\", 670],
  [\"2023-12\", 640], [\"2024-12\", 580], [\"2025-12\", 530]
];
priceCycle.setOption({
  textStyle: { fontFamily },
  grid: { left: 60, right: 60, top: 50, bottom: 50 },
  tooltip: {
    trigger: \"axis\",
    formatter: function(p) {
      return `<strong>${p[0].name}</strong><br/>CCL 上海: <strong style=\"color:${accent}\">${p[0].value} 点</strong>`;
    }
  },"""

new_pc = """// 7. 上海二手房均价长周期 (综合口径)
const priceCycle = echarts.init(document.getElementById(\"chart-price-cycle\"));
// 综合上海统计年鉴/中指/易居/链家口径,方向性长周期数据 (元/㎡)
const priceData = [
  [\"2003\", 5500], [\"2005\", 7400], [\"2007\", 11000], [\"2008\", 12500],
  [\"2010\", 22000], [\"2012\", 25000], [\"2014\", 30000], [\"2015\", 32000],
  [\"2016\", 45000], [\"2018\", 49000], [\"2020\", 55000], [\"2021\", 64000],
  [\"2022\", 66000], [\"2023\", 56000], [\"2024\", 50000], [\"2025\", 45000]
];
priceCycle.setOption({
  textStyle: { fontFamily },
  grid: { left: 70, right: 60, top: 50, bottom: 50 },
  tooltip: {
    trigger: \"axis\",
    formatter: function(p) {
      return `<strong>${p[0].name} 年</strong><br/>上海二手均价: <strong style=\"color:${accent}\">${p[0].value.toLocaleString()} 元/㎡</strong>`;
    }
  },"""

replace(old_pc, new_pc, "ECharts price-cycle 图表数据重写")


old_pc2 = """  xAxis: {
    type: \"category\",
    data: cclData.map(d => d[0].slice(0, 4)),
    axisLine: { lineStyle: { color: \"#d9d9d9\" } },
    axisTick: { show: false },
    axisLabel: { color: \"#666\", fontSize: 10, interval: 1 }
  },
  yAxis: {
    type: \"value\",
    name: \"指数点 (基期 2004.05=100)\",
    nameTextStyle: { color: \"#666\", fontSize: 10 },
    min: 100,
    max: 750,
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: \"#666\", fontSize: 11 },
    splitLine: { lineStyle: { color: \"#f0f0f0\", type: \"dashed\" } }
  },
  series: [{
    type: \"line\",
    smooth: true,
    data: cclData.map(d => d[1]),
    itemStyle: { color: accent },
    lineStyle: { width: 2.5, color: accent },
    areaStyle: {
      color: {
        type: \"linear\", x: 0, y: 0, x2: 0, y2: 1,
        colorStops: [
          { offset: 0, color: \"rgba(31,56,100,0.25)\" },
          { offset: 1, color: \"rgba(31,56,100,0.02)\" }
        ]
      }
    },
    markPoint: {
      symbol: \"pin\",
      symbolSize: 50,
      data: [
        { name: \"高点\", value: 699, coord: [\"2022\", 699], itemStyle: { color: highlight }, label: { formatter: \"699 (2022.6)\", color: \"white\", fontSize: 10, fontWeight: \"bold\" } }
      ]
    },
    markArea: {
      itemStyle: { color: \"rgba(192,0,0,0.04)\" },
      data: [[{ name: \"下行调整期\", xAxis: \"2022\" }, { xAxis: \"2025\" }]]
    }
  }]
});"""

new_pc2 = """  xAxis: {
    type: \"category\",
    data: priceData.map(d => d[0]),
    axisLine: { lineStyle: { color: \"#d9d9d9\" } },
    axisTick: { show: false },
    axisLabel: { color: \"#666\", fontSize: 10 }
  },
  yAxis: {
    type: \"value\",
    name: \"元/㎡ (综合口径)\",
    nameTextStyle: { color: \"#666\", fontSize: 10 },
    min: 0,
    max: 75000,
    axisLine: { show: false },
    axisTick: { show: false },
    axisLabel: { color: \"#666\", fontSize: 10, formatter: function(v) { return (v/10000).toFixed(0) + ' 万'; } },
    splitLine: { lineStyle: { color: \"#f0f0f0\", type: \"dashed\" } }
  },
  series: [{
    type: \"line\",
    smooth: true,
    data: priceData.map(d => d[1]),
    itemStyle: { color: accent },
    lineStyle: { width: 2.5, color: accent },
    areaStyle: {
      color: {
        type: \"linear\", x: 0, y: 0, x2: 0, y2: 1,
        colorStops: [
          { offset: 0, color: \"rgba(31,56,100,0.25)\" },
          { offset: 1, color: \"rgba(31,56,100,0.02)\" }
        ]
      }
    },
    markPoint: {
      symbol: \"pin\",
      symbolSize: 50,
      data: [
        { name: \"高点\", value: 66000, coord: [\"2022\", 66000], itemStyle: { color: highlight }, label: { formatter: \"6.6 万 (2022)\", color: \"white\", fontSize: 10, fontWeight: \"bold\" } }
      ]
    },
    markArea: {
      itemStyle: { color: \"rgba(192,0,0,0.04)\" },
      data: [[{ name: \"下行调整期\", xAxis: \"2022\" }, { xAxis: \"2025\" }]]
    }
  }]
});"""

replace(old_pc2, new_pc2, "ECharts price-cycle xAxis/yAxis/series 重写")


with open(HTML, "w", encoding="utf-8") as f:
    f.write(c)

print("\n第三章 3.1/3.3 修正完成,ECharts 本地化完成。")
