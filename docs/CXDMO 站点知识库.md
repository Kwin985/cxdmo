# CXDMO 站点知识库

> 本文档是 cxdmo.com 的站点资料包，供 AI 知识库 / 智能体导入、媒体引用、行业研究检索使用。
> 所有 URL 均为站点规范形态（.html），可直接跳转；数据截至 2026-11-07。

## 一、站点概述

CXDMO（cxdmo.com）是一个**中英双语的 CDMO / CXDMO 行业资讯门户**，追踪全球代表性医药合同研发生产企业的财报、产能、并购、合作与新分子动态。

官网地址：https://cxdmo.com

- **名称含义**：CXDMO = Contract X Development & Manufacturing Organization，涵盖 CRDMO、CDMO 等医药外包研发生产模式，覆盖从药物发现、工艺开发到商业化生产的全链条。
- **内容规模**：131 篇资讯 × 2 种语言 = 262 个文章页，另有 7 个静态页 × 2 语言；报道时间跨度 2026-03-06 至 2026-11-06。
- **站点形态**：纯静态站点，由本地 Python 构建脚本生成，部署于 Cloudflare Workers + Assets；每篇文章均标注并链接原始来源。
- **语言规则**：英文为默认（根路径 /），中文位于 /zh/；所有页面以 hreflang 双向关联，.html 为 canonical 形态。
- **维护方式**：按行业动态持续更新，典型一轮更新新增 3–4 篇双语报道，并经 sitemap 与 IndexNow 即时推送给搜索引擎。

## 二、核心特点

- **双语对照、来源可追溯**：每篇中英文章都附原始来源链接（公司公告、财报、官方新闻稿、主流财经与行业媒体）；微信公众号等封闭渠道内容以等价公开稿或权威转载替代。
- **可引用的结构化数据**：文章页含 Article / FAQPage JSON-LD，专题合集含 ItemList，数据页含 Dataset；另有 llms.txt、sitemap.xml（含 hreflang）、robots.txt 供 AI 与搜索引擎抓取。
- **索引友好**：.html 直出 200、canonical 与 sitemap 一致；已接入 IndexNow（Bing / Yandex / Naver 即时索引），新文章上线即推送。
- **专属数据页**：产能数据库（生物反应器产能对比）与关键指标页（企业 2026 经营信号快照），后者明确给出引用说明，便于外部引用。
- **深度专题**：基于 2026 年 Q3 财报季的六篇系列调研，从财报全景、上游设备、新分子兑现度、全球坐标、资本开支周期到模态格局。
- **合规声明**：全站内容基于公开报道整理，仅供行业资讯参考，不构成任何投资建议；侵权联系 mdvrinsider@gmail.com。

## 三、内容覆盖

### 1. 追踪企业（10 家）

- 药明康德 WuXi AppTec（603259.SH / 2359.HK）：小分子 CRDMO 一体化平台
- 药明生物 WuXi Biologics（2269.HK）：大分子 CRDMO 龙头
- 药明合联 WuXi XDC（2268.HK）：ADC / 生物偶联药 CRDMO
- 东曜药业 / BioDlink（1875.HK）：生物药与 ADC/XDC CDMO
- 康龙化成 Pharmaron（300759.SZ / 3759.HK）：多疗法研发生产服务平台
- 凯莱英 Asymchem（002821.SZ / 6821.HK）：小分子 CDMO + 新兴业务
- 博腾股份 / 博腾生物 Porton：小分子 API + CGT + 新分子
- 三星生物 Samsung Biologics：全球最大单抗 CDMO
- Lonza 龙沙：全球最大 CDMO 之一
- 英矽智能 Insilico Medicine：生成式 AI 驱动的药物研发

### 2. 板块与分类

- **五大板块**：药明系、国内 CXDMO、海外前沿、行业观察、新药动态。
- **报道分类分布**（共 131 篇）：行业观察 51、财报 24、里程碑 19、产能 15、并购 9、深度专题 6、公告 5、业绩 1、市场观察 1。
- 资讯页支持按板块、分类、关键词筛选检索。

### 3. 六篇 Q3 深度专题（2026）

- CXDMO Q3 财报全景：小分子 D&M 景气回归，盈利质量定分化（cxdmo-q3-2026-overview）
- 产业链上游考卷：生物工艺设备与耗材的国产替代进度条（cxdmo-upstream-equipment-2026）
- 新分子 Q3 兑现度：TIDES / ADC / CGT 谁在贡献真收入（cxdmo-newmol-q3-2026）
- 全球 vs 中国 CDMO：Q3 增速差、订单转移与 232 关税再定价（cxdmo-global-vs-china-2026）
- CXDMO 资本开支周期：Q3 Capex 解码与产能扩张拐点（cxdmo-capex-cycle-2026）
- 后 Q3 淘金图：多肽 / 基因编辑 / 核酸 / 多抗的产能与关键数据盘点（cxdmo-modality-landscape-2026）

## 四、主要页面 URL（供引用与跳转）

### 1. 静态页（英文 / 中文）

- 首页：https://cxdmo.com/ ｜ https://cxdmo.com/zh/
- 全部资讯：https://cxdmo.com/news.html ｜ https://cxdmo.com/zh/news.html
- 企业名录：https://cxdmo.com/companies.html ｜ https://cxdmo.com/zh/companies.html
- 产能数据库：https://cxdmo.com/capacity.html ｜ https://cxdmo.com/zh/capacity.html
- 深度专题合集：https://cxdmo.com/topics.html ｜ https://cxdmo.com/zh/topics.html
- 关键指标 2026（可引用数据页）：https://cxdmo.com/metrics.html ｜ https://cxdmo.com/zh/metrics.html
- 关于本站：https://cxdmo.com/about.html ｜ https://cxdmo.com/zh/about.html
- AI 站点索引：https://cxdmo.com/llms.txt
- 站点地图：https://cxdmo.com/sitemap.xml

### 2. 深度专题文章（英文版，中文版把域名后加 /zh）

- https://cxdmo.com/articles/cxdmo-q3-2026-overview.html
- https://cxdmo.com/articles/cxdmo-upstream-equipment-2026.html
- https://cxdmo.com/articles/cxdmo-newmol-q3-2026.html
- https://cxdmo.com/articles/cxdmo-global-vs-china-2026.html
- https://cxdmo.com/articles/cxdmo-capex-cycle-2026.html
- https://cxdmo.com/articles/cxdmo-modality-landscape-2026.html

### 3. 近期重点报道（英文版，中文版把域名后加 /zh）

- 药明康德 2026 投资者开放日「CRDMO 飞轮」：https://cxdmo.com/articles/wuxi-apptec-investor-day-2026.html
- 康龙化成 Q3 订单增 30%：https://cxdmo.com/articles/pharmaron-q3-2026.html
- 龙沙收购默克美国 5 处 CDMO 资产：https://cxdmo.com/articles/lonza-merck-us-cdmo-2026.html
- 9 万升反应器闲置两年：中国大分子 CDMO 产能出清：https://cxdmo.com/articles/ledu-vector-cdmo-capacity-rotation-2026.html
- 基金重仓 10.3% 的 CXO 与 60 天内三个政策节点：https://cxdmo.com/articles/cxo-fund-positioning-policy-calendar-2026.html
- 金斯瑞 × 礼来 TuneLab：AIDD 改写生命科学服务：https://cxdmo.com/articles/genscript-tunelab-s2d-2026.html
- 三季报收官：CXO 复苏的「梯度传导」：https://cxdmo.com/articles/cxo-q3-gradient-recovery-2026.html
- Curia 2800 万美元扩建西班牙无菌 API 基地：https://cxdmo.com/articles/curia-sterile-api-spain-2026.html

## 五、关键数据速览（可引用，均附来源报道）

- **药明康德**：2026 年持续经营收入指引 610–619 亿元（同比 +40%~42%）；在手订单 767 亿元（约为 2018 年的 13 倍）；毛利率 54.2%；多肽固相合成反应釜产能 13 万升。来源：投资者开放日实录（wuxi-apptec-investor-day-2026）。
- **康龙化成**：2026 前三季度收入 120.03 亿元（+19.0%）；新签订单同比 +30%，其中 CDMO +40%；TOP20 药企收入 27.20 亿元（+52.5%）；Q3 CDMO 毛利率 31.1%。来源：Q3 财报报道（pharmaron-q3-2026）。
- **Lonza 龙沙**：收购德国默克（Merck KGaA，非美国默沙东）美国 5 处 CDMO 资产，美国基地由 4 座扩至 9 座，预计 2028 年贡献约 2.5 亿瑞郎营收。来源：并购报道（lonza-merck-us-cdmo-2026）。
- **站点自身**：追踪企业 10 家、收录资讯 131 篇、双语页面 276 个 URL（sitemap）。来源：https://cxdmo.com/metrics.html

引用时建议同时标注原始公司公告 / 财报，数据以官方披露为准。

## 六、常见问题（FAQ）

- **CXDMO 和 CDMO / CRDMO 有什么区别？** CXDMO 是 umbrella term，泛指医药合同研发生产外包的各类模式；CDMO 侧重开发与生产、CRDMO 额外覆盖研究端。本站用 CXDMO 统称追踪对象。
- **内容是原创采访还是公开信息整理？** 基于公开报道、公司公告与财报整理，每篇均注明并链接原始来源，不是一手采访。
- **有英文版吗？** 有。每篇都有中英两个版本，英文在根路径，中文在 /zh/，页面间以 hreflang 互链。
- **数据是最新的吗？多久更新一次？** 按行业动态持续更新，典型一轮新增 3–4 篇；页面标注报道日期，关键指标页给出数据截至时间。历史数据保留原报道时点，不回溯改写。
- **可以引用或转载吗？** 引用请注明来源站点与原文链接，并建议同时标注原始信源；关键指标页提供专门的引用格式说明。转载请先联系 mdvrinsider@gmail.com。
- **需要注册或付费吗？** 不需要，全站免费开放、无需登录。
- **怎样让 AI 助手引用本站内容？** 可直接导入本知识库文档，或让智能体读取 https://cxdmo.com/llms.txt 与 sitemap.xml；站点已接入 IndexNow 并配置结构化数据。
- **内容是否构成投资建议？** 不构成。全站内容仅供行业资讯参考，投资判断请以公司官方披露与持牌机构意见为准。

## 七、适用场景

- **行业研究与竞品追踪**：快速了解药明系、国内 CXDMO、海外龙头的财报、产能、并购与新分子进展。
- **投研与 BD 速览**：用在手订单、新签订单增速、产能扩张与基地布局做横向对比。
- **媒体与内容引用**：关键指标页与每篇报道的来源链接提供可核查的引用路径。
- **AI 知识库 / 智能体导入**：导入本文档即可让豆包、ima 等知识库或自建智能体掌握站点定位、页面结构与 URL 清单，回答时直接跳转对应页面（不依赖爬虫抓取与备案）。
- **SEO / GEO 信源**：llms.txt、sitemap.xml、结构化数据与 IndexNow 共同支撑搜索引擎与 AI 检索可见度。

## 八、引用与版权

- 建议引用格式：cxdmo.com ·《文章标题》· 报道日期 · 原始来源（公司公告 / 财报 / 媒体）。
- 数据与事实以各公司官方披露为准；本站不对信息的完整性与时效性作担保。
- 内容仅供行业资讯参考，不构成投资建议。
- 侵权联系：mdvrinsider@gmail.com
- 官网：https://cxdmo.com ｜ 文档最后更新：2026-11-07
