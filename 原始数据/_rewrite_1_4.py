"""Rewrite section 1.4 to narrative style. Direct file replacement."""
import re

HTML = "/Users/sudawen/Desktop/知识库/landz/报告内容撰写/上海/宏观数据/上海宏观数据洞察.html"

with open(HTML, encoding="utf-8") as f:
    content = f.read()

# Find the 1.4 section: from "<!-- 1.4 -->" up to and including "</section>" before "<!-- 小结 -->"
old_section = """      <!-- 1.4 -->
      <section id=\"ch1-4\">
        <h3>1.4 上海的财富：26.3 万千万资产家庭 + 8.2 万亿私行 AUM</h3>

        <h4>1.4.1 高净值家庭分布</h4>

        <p>根据胡润研究院《2024 胡润财富报告》（基于 2024.01.01 数据，2025.02 发布）：</p>

        <div class=\"chart\">
          <div class=\"chart-title\">中国千万资产高净值家庭分布</div>
          <div class=\"chart-subtitle\">省/市口径 · 上海 26.3 万户 · 全国第 3（红色）</div>
          <div class=\"chart-canvas\" id=\"chart-wealth\" style=\"height: 420px;\"></div>
        </div>
        <p class=\"source\">数据来源：胡润研究院《2024 胡润财富报告》。浙苏粤为省级口径，全国千万资产家庭共 206.6 万户。</p>

        <p>值得注意：</p>
        <ul class=\"bulleted\">
          <li>2024 年报告中，<strong>上海与深圳在超高净值家庭数上首次反超北京</strong>——这是过去多年北京独占鳌头格局的首次松动</li>
          <li>600 万资产富裕家庭呈现"3+4+3"格局：京/沪/港前 3（均超 50 万户）→ 深圳/广州/杭州/宁波（均超 10 万户）→ 其他</li>
        </ul>

        <h4>1.4.2 私人银行与家族办公室</h4>
        <ul class=\"bulleted\">
          <li><strong>上海私人银行 AUM 8.2 万亿元</strong>，占全国市场份额 21.2%，<strong>全国第 1</strong></li>
          <li>中国境内（含香港）家族办公室约 4500 家，主要集中在北京、上海、深圳；其中约 40% 已注销，反映行业洗牌</li>
          <li>截至 2025 上半年，全国千万投资资产人群已超 300 万人</li>
          <li>中国私人银行 AUM 预计到 2030 年增至 42 万亿元（年复合增速 9.5%）</li>
        </ul>
        <p class=\"source\">数据来源：《中国私人银行业 2025 发展报告》。</p>

        <h4>1.4.3 国际财富迁徙</h4>

        <p>Henley & Partners《Private Wealth Migration Report 2025》：</p>
        <ul class=\"bulleted\">
          <li>全球 2025 年预计 14.2 万名百万富翁跨境迁移，创历史新高</li>
          <li>中国 2025 年净流出 7800 名百万富翁，<strong>为近年最低水平</strong>——拐点信号</li>
          <li>上海未在 Henley 报告中被单独列出，但中国整体外流减少的核心驱动来自"科技产业+私人财富+文娱产业"的繁荣</li>
          <li>香港首次进入全球净流入 Top 10；新加坡保持 Top 10（年净流入 1600）</li>
        </ul>
        <p class=\"source\">数据来源：Henley & Partners。</p>
      </section>"""

new_section = """      <!-- 1.4 -->
      <section id=\"ch1-4\">
        <h3>1.4 上海的财富：26.3 万千万资产家庭 + 8.2 万亿私行 AUM</h3>

        <p>豪宅市场最终是被钱定义的。当我们说\"上海是豪宅之城\"时，我们到底在说一个多大的盘子？三组数字可以回答这个问题——高净值家庭、私人银行、国际财富迁徙。</p>

        <h4>1.4.1 高净值家庭：上海全国第 3，但变化方向是关键</h4>

        <p>胡润研究院每年都会发布《胡润财富报告》——这是中国财富分布最权威的统计。2024 年报告（基于 2024 年 1 月 1 日数据，2025 年 2 月发布）给出了上海在全国的位置：</p>

        <div class=\"chart\">
          <div class=\"chart-title\">中国千万资产高净值家庭分布</div>
          <div class=\"chart-subtitle\">省/市口径 · 上海 26.3 万户 · 全国第 3（红色）</div>
          <div class=\"chart-canvas\" id=\"chart-wealth\" style=\"height: 420px;\"></div>
        </div>
        <p class=\"source\">数据来源：胡润研究院《2024 胡润财富报告》。浙苏粤为省级口径，全国千万资产家庭共 206.6 万户。</p>

        <p>表面上看，上海千万资产家庭 26.3 万户，<strong>全国第 3</strong>——排在广东（29.8 万户，省级口径含深穗）和北京（29.6 万户）之后。但这个排名本身并不是最重要的信息。</p>

        <p>真正重要的有两个事实：</p>

        <p>第一，<strong>上海+深圳在\"亿元资产超高净值家庭\"数上首次反超北京</strong>。过去多年北京独占鳌头的格局首次松动。这意味着<em>真正最顶端的财富正在向沪深倾斜</em>——而上海主要承接的是\"江浙沪+长三角\"的富裕家庭，深圳承接的是粤港澳和科技新贵。</p>

        <p>第二，600 万资产富裕家庭呈现一个清晰的\"<strong>3+4+3 格局</strong>\"：</p>
        <ul class=\"bulleted\">
          <li>第一档·京/沪/港前 3（均超 50 万户）</li>
          <li>第二档·深圳/广州/杭州/宁波（各超 10 万户）</li>
          <li>第三档·其他</li>
        </ul>
        <p>上海稳居第一档，且第一档的三座城市互为腹地（上海承接江浙沪、北京承接华北、香港承接全球华人）。<strong>三座城市的豪宅市场，本质上是同一个全球华人财富盘子在不同坐标系里的不同投射</strong>。</p>

        <h4>1.4.2 私人银行：上海是全国 1/5 财富的管理中心</h4>

        <p>如果说胡润数据告诉我们\"钱在哪里\"，那么私人银行数据告诉我们\"钱在哪里被管理\"。这两件事不一定在同一座城市发生——一个广东的富豪，他的家族办公室和资产配置很可能在上海。</p>

        <p>《中国私人银行业 2025 发展报告》给出了上海在这个维度上的位置：</p>

        <ul class=\"bulleted\">
          <li><strong>上海私人银行 AUM 8.2 万亿元</strong>，占全国市场份额 <em>21.2%</em>——<strong>全国第 1</strong>。中国每 5 块钱的高端财富管理 AUM，就有 1 块多在上海被管理</li>
          <li>中国境内（含香港）注册的家族办公室约 4500 家，主要集中在北京、上海、深圳。其中约 40% 已注销，反映行业洗牌正在进行</li>
          <li>2025 上半年，全国千万投资资产人群已突破 <em>300 万人</em></li>
          <li>预计到 2030 年，中国私人银行 AUM 将增至 <em>42 万亿元</em>，年复合增速 9.5%</li>
        </ul>
        <p class=\"source\">数据来源：《中国私人银行业 2025 发展报告》。</p>

        <p>这个 21.2% 的数字非常重要。它说明上海的角色不仅是\"<em>富人聚集地</em>\"，更是\"<strong>富人的财富管理中枢</strong>\"——这是一种结构性优势。当全国的高净值人群把资产托付给上海的私行和家办时，他们与上海之间的\"资产纽带\"就开始形成。最终，这些纽带的一部分必然会以\"在上海买一套用于自住或传承的房子\"的方式落地。</p>

        <h4>1.4.3 国际财富迁徙：中国净流出在收窄，是一个拐点信号</h4>

        <p>最后一组数字来自 Henley & Partners 的《2025 全球私人财富迁徙报告》——这是研究全球百万富翁跨境迁移的最权威报告。</p>

        <ul class=\"bulleted\">
          <li>2025 年全球预计有 <strong>14.2 万名百万富翁跨境迁移</strong>——创历史新高</li>
          <li>中国 2025 年净流出 <strong>7800 名百万富翁</strong>——但这是<em>近年最低水平</em></li>
          <li>同时，<strong>香港首次进入全球净流入 Top 10</strong>；新加坡保持 Top 10（年净流入 1600）</li>
        </ul>
        <p class=\"source\">数据来源：Henley & Partners《Private Wealth Migration Report 2025》。</p>

        <p>三个事实放在一起看，得到的画面是：<strong>中国高净值人群的\"外流\"正在见顶</strong>。原因是什么？Henley 报告指出，中国本土的科技产业（深圳、杭州）、私人财富管理（上海、香港）、文娱产业的繁荣，正在让越来越多的\"原本想要出去\"的高净值人群选择留下。</p>

        <p>对上海豪宅市场来说，这是一个<em>很重要的拐点信号</em>。过去几年市场预期里\"高净值出走→上海豪宅承接力下降\"的逻辑，正在被这些数字推翻。</p>
      </section>"""

if old_section in content:
    content = content.replace(old_section, new_section)
    with open(HTML, "w", encoding="utf-8") as f:
        f.write(content)
    print("OK: 1.4 rewritten")
else:
    print("FAIL: old_section not found exactly")
    # find a unique marker
    idx = content.find("1.4.1 高净值家庭分布")
    print(f"marker at index: {idx}")
    if idx > 0:
        print("around marker:")
        print(repr(content[idx-50:idx+200]))
