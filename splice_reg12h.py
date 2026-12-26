#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""安全追加 reg12h 三篇新稿（非追踪企业：Boehringer BioXcellence / SCHOTT Pharma-PSM / Shilpa CDMO）。

按括号深度扫描定位 ARTICLES = [ 与 ARTICLES_EN = { 的闭合位置，避免括号错位。
"""
import json

ZH_ENTRIES = [
    {
        "id": "bioxcellence-eur1b-orders-2026",
        "date": "2026-12-09",
        "company": "勃林格殷格翰 BioXcellence",
        "category": "公告",
        "title": "勃林格 BioXcellence 拿下超 10 亿欧元生物药订单：6 家新客户、2027 年开始交付",
        "summary": "勃林格殷格翰旗下合同生产业务 BioXcellence 与欧洲、亚洲、美国 6 家客户签署累计超 10 亿欧元的长期生物药生产协议，覆盖哺乳动物与微生物双平台，生产服务计划 2027 年启动，为客户拆解「大药企自有 CDMO」的订单逻辑与合同口径。",
        "source": "勃林格殷格翰官网",
        "source_url": "https://www.boehringer-ingelheim.com/partnering/boehringer-ingelheim-bioxcellence/boehringer-ingelheim-bioxcellence-strengthens-biologics-portfolio",
        "body": [
            {"lead": "12 月 9 日，勃林格殷格翰（Boehringer Ingelheim）旗下合同生产业务 BioXcellence 宣布，与来自欧洲、亚洲和美国的 6 家新客户签署长期生物药生产协议，累计合同价值超过 10 亿欧元。生产服务计划自 2027 年启动，客户上市与商业供货仍以监管批准为前提。这是目前欧洲生物药 CDMO 年内披露的最大单笔订单组合之一，也把一个长期被「大药企自有产能」标签遮蔽的玩家推到聚光灯下。"},
            {"h": "超过 10 亿欧元的订单组合，卖的到底是什么"},
            {"p": "官方披露显示，6 个新项目既包含现有客户的追加订单，也包含新客户导入，覆盖后期临床与商业化阶段，横跨哺乳动物细胞培养与微生物生产两大技术平台，主要面向肿瘤与免疫治疗，涉及多种分子格式。BioXcellence 援引其「49 款已上市产品」的交付记录，并列出客户选择它的六项理由：技术专长、相关技术经验、进入 GMP 生产的响应速度、沟通效率、紧密协作与灵活性。"},
            {"img": "/assets/img/bioxcellence-eur1b-orders-2026/g104-biberach.jpg", "caption": "勃林格殷格翰德国比伯拉赫 G104 生物药生产设施：两名身穿洁净服的员工走过不锈钢生物反应器区（来源：勃林格殷格翰官方）"},
            {"h": "「大药企自有 CDMO」为何在这个周期吃到订单"},
            {"p": "BioXcellence 的特殊性在于，它并非独立上市的纯外包 CDMO，而是勃林格殷格翰将自身数十年创新药生产体系对外开放的结果。其哺乳动物与微生物技术在同一全球制造网络内运行，对同时布局抗体、融合蛋白与微生物表达分子的客户而言，可以减少跨平台技术转移与供应商管理成本。与依赖新建产能抢单的模式不同，BioXcellence 卖的是已运行多年的质量体系与 49 款上市产品的交付履历。"},
            {"p": "但合同口径需要冷静解读：超过 10 亿欧元是长期协议的累计名义价值，并不等于已获批药品的销售额；生产服务从 2027 年才启动，客户上市与商业化供货均须等待监管批准。这与本站此前在三星生物「存量合同追加」报道中强调的判据一致——订单额衡量的是需求锁定能力，兑现仍取决于临床与注册进度。"},
            {"table": {
                "caption": "全球头部生物药 CDMO 近期订单与扩张范式对照",
                "head": ["企业", "近期动作", "披露金额 / 规模", "增长逻辑"],
                "rows": [
                    ["勃林格殷格翰 BioXcellence", "12/9 与 6 家客户签长期协议", "累计 >10 亿欧元；2027 年起服务", "自有大药企体系 + 哺乳动物/微生物双平台"],
                    ["三星生物", "2026 全年 4 笔新签 + 6 笔存量追加", "已披露制造订单 1.5869 万亿韩元；存量追加约 4287 亿韩元", "老客户加量贡献约 27% 新增订单"],
                    ["Lonza", "12/15 收购 GeminiMab 全部 IP；12/11 扩 Visp 小分子", "交易金额未披露", "以偶联技术 IP 与产能双线卡位 ADC / 小分子"],
                    ["药明生物", "12/2 收购杭州萧山一体化基地", "原液总产能预计提升 20%，制剂厂增至 21 个", "并购补齐原液与制剂一体化能力"]
                ],
                "notes": "各公司币种、统计口径与披露时点不同，金额不可直接横向加总；数据取自各公司官方公告与本站已收录报道。"
            }},
            {"h": "对产业链的三重信号"},
            {"p": "第一，生物药外包需求正从「单一抗体产能」转向「多分子格式 + 双技术平台」，能同时承接哺乳动物与微生物项目的网络更受后期管线青睐。第二，10 亿欧元级合同的交付起点设在 2027 年，说明 GMP 技术转移与产能排期的前置周期仍在拉长，临期插单空间有限。第三，欧洲本土 CDMO 以质量体系与交付记录而非价格参与竞争，与本站「全球 vs 中国 CDMO」专题中讨论的增速分化形成镜像。"},
            {"links": [
                {"text": "27% 新增订单来自老客户加量：三星生物存量追加", "id": "samsung-existing-contract-addons-2026"},
                {"text": "从卖产能到卖技术：Lonza 买下 GeminiMab 全部 IP", "id": "lonza-geminimab-syndivia-2026"},
                {"text": "全球 vs 中国 CDMO：Q3 增速差与订单转移", "id": "cxdmo-global-vs-china-2026"}
            ]},
            {"faq": [
                {"q": "超过 10 亿欧元是否等于已经锁定的销售收入？", "a": "不是。这是 6 份长期生产协议的累计名义合同价值，包含后期临床与商业化项目；生产服务计划 2027 年开始，客户上市及商业供货仍以监管批准为前提。"},
                {"q": "BioXcellence 与其他大型生物药 CDMO 的核心差异是什么？", "a": "它是勃林格殷格翰对外开放的合同生产业务，依托自有创新药生产体系，在同一全球网络内同时提供哺乳动物细胞培养与微生物制造，并援引 49 款已上市产品的交付记录。"},
                {"q": "为什么 2027 年才开始交付的订单值得关注？", "a": "后期生物药项目的 GMP 技术转移、工艺验证与产能排期通常需要提前锁定；交付起点后移一年，反映头部产能预订周期拉长，也意味着短期现货产能并不充裕。"}
            ]}
        ]
    },
    {
        "id": "schott-pharma-psm-45pct-2026",
        "date": "2026-12-21",
        "company": "SCHOTT Pharma / PSM",
        "category": "并购",
        "title": "肖特医药入股德国 PSM 45%：药包材龙头向下游无菌灌装 CDMO 延伸",
        "summary": "12 月 21 日，SCHOTT Pharma 收购德国小批量无菌灌装 CDMO PSM 45% 股权，以预验证包材 + 低损耗灌装绑定高价值生物药客户。本文拆解这笔非控股入股背后的产能逻辑、Annex 1 与 −70°C 冷链能力，以及药包材与 CDMO 边界的重画。",
        "source": "SCHOTT Pharma 官方公告（EQS）",
        "source_url": "https://www.eqs-news.com/news/corporate/accelerating-go-to-market-for-biologics-schott-pharma-and-german-boutique-cdmo-psm-intensify-their-collaboration-on-aseptic-fill-and-finish-processes-for-specialty-drugs/8c4a322d-6151-4ba1-8a06-24c9396cccb7_en",
        "body": [
            {"lead": "12 月 21 日，药包材与给药系统龙头 SCHOTT Pharma 宣布收购德国无菌灌装 CDMO PSM 45% 股权，交易金额未披露。这不是一次控股型收购，而是「容器供应商 + 精品灌装 CDMO」的资本绑定：SCHOTT Pharma 将无菌灌装专业能力补进服务组合，PSM 则提前锁定预验证包材与新剂型入口，双方共同压缩高价值生物药从临床到商业上市的时间。"},
            {"h": "45% 股权连接的是两个互补缺口"},
            {"p": "PSM GmbH 是位于德国萨尔兰州 Schiffweiler 的家族企业，专注高价值生物药的小到中等批量无菌灌装，覆盖西林瓶、预灌针（PFS）与卡式瓶，服务临床至商业 GMP 供货。作为符合 EU GMP Annex 1 的一站式服务商，PSM 将方法开发、分析、无菌灌装、目视检查、二级包装、GMP 储存与 GDP 运输集于同一场地；冷链可低至 −70°C，并提供受控解冻与 2–8°C 运输。"},
            {"img": "/assets/img/schott-pharma-psm-45pct-2026/psm-schott-ceos.jpg", "caption": "PSM CEO Bianca Bohrer（左）与 SCHOTT Pharma CEO Christian Mias（右）（来源：SCHOTT Pharma，摄影 © Johannes Schembs）"},
            {"p": "对客户最直接的变化在于：SCHOTT Pharma 的玻璃与聚合物预灌针、玻璃西林瓶及卡式瓶已预装在 PSM 产线上，容器选择、灌装工艺与密封完整性在临床阶段即可确定，并可直接放大至商业生产，减少后期换包材带来的重新验证与时间损失。"},
            {"h": "为什么「小批量」正在成为高价值生物药的瓶颈"},
            {"quote": "多数 CDMO 完全有能力为大量患者群体生产大批量药品，但生物药正变得越来越个体化、越来越面向特定患者群。药企需要既能不牺牲质量地生产小批量、又能从设计上把灌装环节产品损失降到最低的伙伴——这正是 PSM 的立身之本。", "by": "Bianca Bohrer，PSM CEO（SCHOTT Pharma 12/21 官方公告）"},
            {"p": "对罕用药、孤儿药与高价值生物药而言，每毫升原液的成本极高，灌装返工或产品损失会被直接放大为商业化成本。SCHOTT Pharma CEO Christian Mias 表示，无菌灌装受严格法规约束，此次合作是其「替客户拆解复杂度、节省上市时间」的又一块拼图。此前 SCHOTT Pharma 已提供容器密封完整性测试（CCIT），并与 SmartSkin Technologies 合作优化灌装线效率；入股 PSM 让服务从「小样灌装」延伸到临床与商业批次。"},
            {"table": {
                "caption": "小批量精品无菌灌装与大型综合 CDMO 的定位对照",
                "head": ["维度", "PSM（小/中批量精品 CDMO）", "大型综合 CDMO 典型定位"],
                "rows": [
                    ["核心批次", "罕用药、孤儿药、高价值生物药的小到中等批量", "面向大患者群体的大批量商业供货"],
                    ["包材适配", "SCHOTT 玻璃/聚合物预灌针、西林瓶、卡式瓶已预装产线", "多包材兼容，通常需单独完成容器与工艺验证"],
                    ["冷链与损耗", "−70°C GMP 储存、2–8°C GDP 运输，全流程为低损耗设计", "按标准化大规模线配置，换线与小批量损耗约束不同"],
                    ["临床→商业", "同一伙伴、同一工艺放大，减少技术转移", "临床与商业场地之间常需技术转移"]
                ],
                "notes": "对照基于 SCHOTT Pharma 12/21 官方公告对 PSM 能力与行业定位的描述，不代表对所有大型 CDMO 的概括。"
            }},
            {"h": "药包材与 CDMO 的边界正在重画"},
            {"p": "SCHOTT Pharma 2026 财年营收 10.54 亿欧元，拥有 17 个生产基地、5000 余名员工与 1800 多家客户，每分钟全球有超过 3 万支注射剂使用其包装产品。此次入股后，它从「卖容器」扩展到「容器 + 灌装工艺协同」，与本站此前报道的康龙化成加码新加坡制剂 CDMO、Curia 扩建西班牙无菌 API 指向同一趋势：制剂与灌装正从配套工序升级为独立竞争壁垒。值得注意的是，45% 股权并非控股，PSM 仍保持家族企业决策路径短、排期灵活的特点。"},
            {"links": [
                {"text": "苏州博腾通过欧盟 QP 审计：CGT 四大模态与 Annex 1 质量门槛", "id": "porton-suzhou-eu-qp-2026"},
                {"text": "Curia 2800 万美元扩建西班牙无菌 API 基地", "id": "curia-sterile-api-spain-2026"},
                {"text": "康龙化成加码新加坡大士制剂 CDMO：股权与投入期账本", "id": "pharmaron-singapore-pharmagend-2026"}
            ]},
            {"faq": [
                {"q": "SCHOTT Pharma 收购 45% 股权是否意味着控股 PSM？", "a": "不是。官方公告表述为收购 45% 股权并深化合作，未披露交易金额，也未宣布控股；PSM 仍为家族企业并独立运营。"},
                {"q": "药包材供应商为什么要入股一家灌装 CDMO？", "a": "高价值生物药的包材选择与灌装工艺高度耦合。入股让 SCHOTT Pharma 获得灌装与低损耗工艺专长，PSM 则提前获得预验证容器与新剂型，双方共同缩短客户上市时间。"},
                {"q": "PSM 的 −70°C 冷链与 Annex 1 合规对客户意味着什么？", "a": "它使冷冻原液、受控解冻、无菌灌装与 2–8°C GDP 运输可在同一质量体系内完成，减少小批量高价值药物的转运风险与产品损失。"}
            ]}
        ]
    },
    {
        "id": "shilpa-peptide-50m-raichur-2026",
        "date": "2026-11-03",
        "company": "Shilpa CDMO",
        "category": "产能",
        "title": "印度 Shilpa CDMO 投 5000 万美元扩多肽：10 kL SPPS、首条商业化线 12 月投运",
        "summary": "印度 Shilpa CDMO 分期投入 5000 万美元，在 Raichur Unit-I 新增 10 kL 固相多肽合成产能，首条商业化线按计划 2026 年 12 月开放、设计年产能最高 1 吨。本文解析其纯化配置、SPPS/LPPS 杂合路线，以及中韩印多肽产能竞赛的真实分水岭。",
        "source": "BioPharm International（刊载 Shilpa CDMO 官方新闻稿）",
        "source_url": "https://www.biopharminternational.com/view/shilpa-cdmo-50-million-peptide-manufacturing-expansion-raichur-india",
        "body": [
            {"lead": "印度 Shilpa CDMO 宣布分期投入 5000 万美元，扩建其卡纳塔克邦 Raichur Unit-I 园区的多肽制造能力，新增 10 kL 固相多肽合成（SPPS）反应器产能。首条商业化生产线按计划于 2026 年 12 月开放，商业供应将在 2027 年逐步爬坡——这条配置 500 L 与 1000 L 反应器的单线设计年产能最高 1 公吨，标志着印度多肽外包从临床级迈向吨级商业供货。"},
            {"h": "10 kL SPPS 与 1 吨/年：钱不只花在合成，更花在纯化"},
            {"p": "Shilpa 在现有 3 条临床阶段产线之上部署第四条商业化线，并计划后续分期增设 2 kL、3 kL、5 kL SPPS 反应器，最终形成 6 条并行 cGMP 产线，其中 1 条专用于细胞毒性多肽生产。首线的下游配置是真正的重点：两根 2 米动态轴向压缩（DAC）柱、10,000 L/h 制备型 HPLC、1,000 L/h 纳滤与 1,000 L 冻干机。公司明确将这笔投资指向多肽放大过程中的纯化瓶颈——长链肽与复杂肽从克级走向吨级时，粗品纯度、杂质谱与制备色谱通量往往先于合成反应器成为制约。"},
            {"img": "/assets/img/shilpa-peptide-50m-raichur-2026/unit1-reactor.jpg", "caption": "Shilpa CDMO 印度 Raichur Unit-I 园区反应釜车间（来源：Shilpa CDMO 新闻稿配图）"},
            {"h": "GLP-1 之外，押注的是复杂肽路线"},
            {"p": "扩产后的平台覆盖 SPPS、液相多肽合成（LPPS）与 SPPS+LPPS 杂合路线，可承接线性、环状与支链多肽，以及含非天然氨基酸、D-氨基酸、脂化、偶联和放射性配体结构的分子；园区同时具备 API、商业连接子、OEB 1–6 高活性原料药与多肽药物偶联物能力，并采用集中式 DCS、PAT 与紫外监测支撑放大与数据完整性。"},
            {"quote": "多肽正在成为制药研发最重要的方向之一，但机会远不止当前的 GLP-1 需求。肿瘤与罕见病创新管线正在产出越来越复杂的分子与偶联物，对路线设计、合成、纯化和放大提出高得多的专业要求。", "by": "Keshav Bhutada，Shilpa CDMO CEO（公司新闻稿）"},
            {"p": "Shilpa CDMO 高级副总裁 Dipak Kalita 补充，随着长链肽放量，生产路线可能需要从固相合成切换到基于片段的杂合路线，这正是多路线平台相对于单一固相产能的价值所在。该品牌于 2026 年 10 月作为 Shilpa Pharma Lifesciences 旗下独立复杂分子 CDMO 品牌亮相，此次扩产是其独立运营后的首个大型产能动作。"},
            {"table": {
                "caption": "中 / 韩 / 印多肽商业化产能近期动作对照",
                "head": ["企业", "近期产能动作", "披露规模", "战略指向"],
                "rows": [
                    ["Shilpa CDMO（印度）", "Raichur Unit-I 分期扩产，首条商业化线 12/2026 投运", "新增 10 kL SPPS；首线最高 1 吨/年；终局 6 条并行 cGMP 线", "GLP-1 + 复杂肽，印度吨级平台"],
                    ["凯莱英（中国）", "天津新分子项目落地", "35 亿元投资；8 个月内两笔合计 55 亿元", "TIDES 产能军备赛加码"],
                    ["三星生物（韩国）", "要约收购多肽龙头 PolyPeptide", "2026-11-02 获得 97.66% 股份", "生物药巨头横向切入多肽"],
                    ["药明康德（中国）", "TIDES 一体化平台持续扩产", "详见本站 T6 模态产能盘点", "多肽一站式 CRDMO 服务溢价"]
                ],
                "notes": "各公司披露口径不同（投资额 / 反应釜体积 / 股权比例），不可直接折算为同一产能单位；均取自公司公告与本站已收录报道。"
            }},
            {"h": "产能落地之后的真正考题"},
            {"p": "需要看清边界：Shilpa 尚未披露客户、具体项目或承诺采购量，后续 2 kL / 3 kL / 5 kL 反应器也没有给出明确时间表；「印度最大多吨级多肽平台之一」是公司自身表述。当中国、韩国与印度的多肽产能在相近窗口集中落地，竞争焦点会从「有没有吨级反应釜」转向「杂质控制、纯化收率与美欧监管合规能否稳定兑现」。这与本站此前对多肽「原料药价格战 vs 服务溢价」以及 GLP-1 下半场的判断一致。"},
            {"links": [
                {"text": "GLP-1 淘金热下半场：多肽 CDMO 从吨级产能到一站式合规", "id": "peptide-glp1-cdmo-2026"},
                {"text": "多肽的两门生意：诺泰原料药价格战与药明 TIDES 服务溢价", "id": "peptide-two-businesses-2026"},
                {"text": "后 Q3 淘金图：多肽 / 基因编辑 / 核酸 / 多抗产能盘点", "id": "cxdmo-modality-landscape-2026"}
            ]},
            {"faq": [
                {"q": "10 kL SPPS 反应器容量和「1 吨/年」是什么关系？", "a": "两者不是同一口径。10 kL 是分阶段新增的固相合成反应器总容积，1 吨/年是首条商业化线（500 L + 1000 L 反应器）的设计年产能上限；后续反应器投运时间与对应产出尚未披露。"},
                {"q": "为什么这家公司特别强调纯化设备？", "a": "长链与复杂多肽放大时，粗品杂质谱与制备色谱通量往往先于合成环节成为瓶颈。首线配套两根 2 米 DAC 柱、10,000 L/h 制备 HPLC、1,000 L/h 纳滤与 1,000 L 冻干机，正是为商业级纯化与收率控制配置。"},
                {"q": "印度多肽产能对全球客户的主要吸引力与风险是什么？", "a": "吸引力在于成本、交付速度与既有的 API 出口体系；风险在于能否以稳定的分析质量、杂质控制和法规合规满足美欧客户要求，以及尚未披露的锚定订单能否支撑后续反应器分期投入。"}
            ]}
        ]
    }
]

EN_ENTRIES = {
    "bioxcellence-eur1b-orders-2026": {
        "title": "Boehringer BioXcellence Books Over EUR 1 Billion in Biologics Contracts: Six New Customers, Supply Starting 2027",
        "summary": "Boehringer Ingelheim's contract manufacturing arm BioXcellence signed long-term biologics agreements with six customers across Europe, Asia and the US worth over EUR 1 billion, spanning mammalian and microbial production from 2027.",
        "source": "Boehringer Ingelheim",
        "source_url": "https://www.boehringer-ingelheim.com/partnering/boehringer-ingelheim-bioxcellence/boehringer-ingelheim-bioxcellence-strengthens-biologics-portfolio",
        "body": [
            {"lead": "On 9 December 2026, Boehringer Ingelheim BioXcellence announced long-term biologics manufacturing agreements with six new customers from Europe, Asia and the United States, with a cumulative contract value exceeding EUR 1 billion. Manufacturing services are scheduled to begin in 2027, while customer launches and planned commercial supply remain subject to regulatory approvals. It is one of the largest single order packages disclosed by a European biologics CDMO this year, and it brings a player long shadowed by its parent's in-house manufacturing into clear view."},
            {"h": "What the EUR 1 billion package actually covers"},
            {"p": "According to the official release, the six programmes combine additional business with existing partners and newly onboarded customers. They cover late-stage and commercial biologics across multiple molecule formats, primarily in oncology and immunology, and draw on both mammalian cell culture and microbial manufacturing within BioXcellence's global network. The business cites a track record of 49 marketed products and lists six reasons customers chose it: scientific expertise, relevant technology experience, speed to GMP manufacturing, responsiveness, close collaboration and flexibility."},
            {"img": "/assets/img/bioxcellence-eur1b-orders-2026/g104-biberach.jpg", "caption": "Two employees in cleanroom attire walk through Boehringer Ingelheim's G104 biologics production facility in Biberach, Germany (source: Boehringer Ingelheim)"},
            {"h": "Why a pharma-owned CDMO won this cycle"},
            {"p": "BioXcellence is not a stand-alone pure-play CDMO; it is Boehringer Ingelheim's externally offered contract manufacturing business, built on decades of producing the group's own innovative medicines. Running mammalian and microbial platforms inside one global network helps customers developing antibodies, fusion proteins and microbial-expressed molecules reduce cross-platform tech transfers and supplier overhead. Rather than competing on newly built capacity alone, BioXcellence sells an established quality system and a 49-product commercial delivery record."},
            {"p": "The contract figure still needs careful reading: over EUR 1 billion is the cumulative nominal value of long-term agreements, not booked sales of approved medicines. Services start in 2027, and commercial supply depends on regulatory approvals. That distinction matches the yardstick applied in our coverage of Samsung Biologics' existing-contract add-ons: order value measures demand lock-in, while conversion depends on clinical and registration progress."},
            {"table": {
                "caption": "Recent order and expansion models among leading biologics CDMOs",
                "head": ["Company", "Recent move", "Disclosed scale", "Growth logic"],
                "rows": [
                    ["Boehringer Ingelheim BioXcellence", "9 Dec: six long-term customer agreements", "Cumulative >EUR 1bn; services from 2027", "Pharma-owned system plus mammalian/microbial dual platform"],
                    ["Samsung Biologics", "4 new contracts + 6 existing-contract increases in 2026", "KRW 1.5869tn disclosed manufacturing orders; ~KRW 428.7bn add-ons", "Existing-client volume expansion ~27% of annual orders"],
                    ["Lonza", "15 Dec: GeminiMab IP acquisition; 11 Dec: Visp small-molecule expansion", "Deal value undisclosed", "Locking ADC and small molecules via IP plus capacity"],
                    ["WuXi Biologics", "2 Dec: Hangzhou Xiaoshan integrated site acquisition", "Drug substance capacity expected +20%; 21 drug product sites", "M&A filling integrated DS/DP capacity"]
                ],
                "notes": "Currencies, reporting bases and disclosure dates differ; figures are not directly additive. All taken from official disclosures and previously published CXDMO coverage."
            }},
            {"h": "Three signals for the supply chain"},
            {"p": "First, biologics outsourcing is shifting from single-modality antibody capacity to multi-format, dual-platform networks. Second, a delivery start in 2027 shows that GMP tech transfer and capacity reservation lead times remain long, leaving little room for late spot orders. Third, European incumbents compete on quality systems and delivery history rather than price, mirroring the growth divergence discussed in our global-versus-China CDMO analysis."},
            {"links": [
                {"text": "27% of new orders from existing clients: Samsung Biologics contract add-ons", "id": "samsung-existing-contract-addons-2026"},
                {"text": "From capacity to technology: Lonza acquires all GeminiMab IP", "id": "lonza-geminimab-syndivia-2026"},
                {"text": "Global vs China CDMO: Q3 growth gap and order shifts", "id": "cxdmo-global-vs-china-2026"}
            ]},
            {"faq": [
                {"q": "Does the over EUR 1 billion figure equal recognised revenue?", "a": "No. It is the cumulative nominal value of six long-term manufacturing agreements covering late-stage and commercial programmes. Services begin in 2027 and customer launches or commercial supply remain subject to regulatory approval."},
                {"q": "How does BioXcellence differ from other large biologics CDMOs?", "a": "It is Boehringer Ingelheim's contract manufacturing business built on the group's own production system, combining mammalian cell culture and microbial manufacturing in one global network, with a cited track record of 49 marketed products."},
                {"q": "Why does a 2027 start date matter?", "a": "Late-stage biologics require advance GMP tech transfer, process validation and slot reservation. A 2027 start indicates that lead times at leading facilities remain extended and near-term spot capacity is limited."}
            ]}
        ]
    },
    "schott-pharma-psm-45pct-2026": {
        "title": "SCHOTT Pharma Takes 45% Stake in PSM: Packaging Leader Moves Into Aseptic Fill-Finish CDMO",
        "summary": "SCHOTT Pharma acquired a 45% stake in German boutique CDMO PSM to pair pre-validated containment with low-loss aseptic fill-finish for high-value biologics, orphan drugs and small-to-medium batches.",
        "source": "SCHOTT Pharma (EQS News)",
        "source_url": "https://www.eqs-news.com/news/corporate/accelerating-go-to-market-for-biologics-schott-pharma-and-german-boutique-cdmo-psm-intensify-their-collaboration-on-aseptic-fill-and-finish-processes-for-specialty-drugs/8c4a322d-6151-4ba1-8a06-24c9396cccb7_en",
        "body": [
            {"lead": "On 21 December 2026, SCHOTT Pharma, a leader in drug containment and delivery systems, announced the acquisition of a 45% stake in German aseptic fill-finish CDMO PSM. The purchase price was not disclosed. This is not a controlling acquisition but a capital tie-up between a container supplier and a boutique fill-finish CDMO: SCHOTT Pharma adds fill-finish expertise to its portfolio while PSM gains pre-validated packaging formats and faster access to new formats, shortening time-to-market for high-value biologics."},
            {"h": "Two gaps connected by a 45% stake"},
            {"p": "PSM GmbH is a family-owned CDMO based in Schiffweiler, Saarland, specialising in aseptic fill-finish of small and medium batches of high-value biopharmaceuticals in vials, prefilled syringes and cartridges, from clinical through commercial GMP supply. As an EU GMP Annex 1 compliant one-stop shop, it covers method and process development, analytics, aseptic filling, visual inspection, secondary packaging, GMP storage and GDP-compliant transport, with cold chain down to -70 degrees C and controlled 2-8 degrees C logistics."},
            {"img": "/assets/img/schott-pharma-psm-45pct-2026/psm-schott-ceos.jpg", "caption": "Bianca Bohrer, CEO of PSM (left), and Dr. Christian Mias, CEO of SCHOTT Pharma (right) (source: SCHOTT Pharma; photo by Johannes Schembs)"},
            {"p": "For customers, the immediate practical change is that SCHOTT Pharma's glass and polymer prefilled syringes, glass vials and cartridges are already pre-installed on PSM's lines. Container selection and filling conditions defined in clinical phases can be scaled directly to commercial production, avoiding re-validation and delays from late packaging changes."},
            {"h": "Why small batches have become a bottleneck for high-value biologics"},
            {"quote": "Most CDMOs are perfectly positioned to manufacture large drug quantities for numerous patient populations. Yet, biological drugs are becoming increasingly individualized and tailored to specific patient groups. Therefore, pharmaceutical companies need partners to manufacture smaller batches without compromising quality and to reduce product losses in fill and finish to a minimum by design. This is what PSM stands for.", "by": "Bianca Bohrer, CEO of PSM (SCHOTT Pharma official release, 21 Dec 2026)"},
            {"p": "For orphan drugs and high-value biologics, every millilitre of drug substance is costly, so fill-finish rework or loss translates directly into commercial expense. SCHOTT Pharma CEO Christian Mias said pharmaceutical fill-and-finish is subject to strict regulatory requirements and described the collaboration as another building block in reducing complexity and saving time for customers. SCHOTT Pharma already offers Container Closure Integrity Testing and has worked with SmartSkin Technologies on filling-line efficiency; the PSM stake extends its service beyond small-sample filling into clinical and commercial batches."},
            {"table": {
                "caption": "Boutique small-batch fill-finish versus large-scale CDMO positioning",
                "head": ["Dimension", "PSM (small/medium-batch boutique CDMO)", "Large integrated CDMO (typical)"],
                "rows": [
                    ["Core batches", "Orphan drugs, rare-disease therapies and high-value biologics in small/medium batches", "Large commercial batches for broad patient populations"],
                    ["Container fit", "SCHOTT glass/polymer PFS, vials and cartridges pre-installed on lines", "Multi-container compatibility; separate container and process validation"],
                    ["Cold chain and loss", "-70 degrees C GMP storage, 2-8 degrees C GDP transport, low-loss process design", "Standardised large-scale lines with different changeover and small-batch loss constraints"],
                    ["Clinical to commercial", "Same partner and process scale-up, reducing tech transfer", "Tech transfer often required between clinical and commercial sites"]
                ],
                "notes": "Comparison based on SCHOTT Pharma's 21 December 2026 official description of PSM's capabilities and market positioning; not a generalisation about all large CDMOs."
            }},
            {"h": "Redrawing the boundary between packaging and CDMO"},
            {"p": "SCHOTT Pharma generated EUR 1,054 million in fiscal 2026 revenue across 17 manufacturing sites, more than 5,000 employees and over 1,800 customers; every minute more than 30,000 injections are packed in a SCHOTT Pharma product. The stake moves the company from selling containers toward container-plus-fill-process coordination, echoing Pharmaron's Singapore drug-product investment and Curia's sterile API expansion: formulation and fill-finish are becoming competitive moats in their own right. Notably, 45% is not a controlling stake, preserving PSM's short decision paths and flexible scheduling."},
            {"links": [
                {"text": "Suzhou Porton clears EU QP audit across four modalities", "id": "porton-suzhou-eu-qp-2026"},
                {"text": "Curia's USD 28m sterile API expansion in Spain", "id": "curia-sterile-api-spain-2026"},
                {"text": "Pharmaron's Singapore PharmaGend equity increase and investment ledger", "id": "pharmaron-singapore-pharmagend-2026"}
            ]},
            {"faq": [
                {"q": "Does SCHOTT Pharma's 45% stake mean it controls PSM?", "a": "No. The official announcement describes a 45% equity stake and deeper collaboration, with no purchase price disclosed and no announcement of control; PSM remains a family-owned company."},
                {"q": "Why would a drug containment supplier invest in a fill-finish CDMO?", "a": "For high-value biologics, container choice and filling conditions are tightly coupled. The stake gives SCHOTT Pharma fill-finish and low-loss process expertise while giving PSM early access to pre-validated formats, reducing customers' time-to-market."},
                {"q": "What do PSM's -70 degrees C cold chain and Annex 1 compliance offer clients?", "a": "Frozen drug substance handling, controlled thawing, aseptic filling and 2-8 degrees C GDP transport can run within one quality system, cutting transfer risk and product loss for small, high-value batches."}
            ]}
        ]
    },
    "shilpa-peptide-50m-raichur-2026": {
        "title": "India's Shilpa CDMO Commits USD 50m to Peptide Capacity: 10 kL SPPS, First Commercial Line Due in December",
        "summary": "Shilpa CDMO is investing USD 50 million in phases at Raichur Unit-I to add 10 kL of SPPS reactor capacity; its first commercial line, due to open in December 2026, is designed for up to one metric tonne a year.",
        "source": "BioPharm International (Shilpa CDMO press release)",
        "source_url": "https://www.biopharminternational.com/view/shilpa-cdmo-50-million-peptide-manufacturing-expansion-raichur-india",
        "body": [
            {"lead": "Shilpa CDMO is deploying USD 50 million in phased investments to expand peptide manufacturing at its Unit-I campus in Raichur, Karnataka, adding 10 kL of solid-phase peptide synthesis (SPPS) reactor capacity. A fourth line dedicated to commercial manufacturing is scheduled to open in December 2026, with commercial supply ramping through 2027. Equipped with 500 L and 1,000 L reactors, the line is designed for annual output of up to one metric tonne, moving Indian peptide outsourcing from clinical scale into commercial tonne-scale supply."},
            {"h": "10 kL SPPS and one tonne a year: the money goes to purification too"},
            {"p": "The commercial line builds on three existing clinical-phase lines, with further 2 kL, 3 kL and 5 kL SPPS reactors planned in phases to create six parallel cGMP lines, one of them dedicated to cytotoxic peptide manufacturing. Downstream equipment is the real focal point: two 2-metre dynamic axial compression (DAC) columns, a preparative HPLC system rated at 10,000 litres per hour, 1,000 litres per hour nanofiltration and a 1,000-litre lyophiliser. The company explicitly frames the investment around peptide purification bottlenecks, which often constrain long-chain and complex peptides before reactor volume does."},
            {"img": "/assets/img/shilpa-peptide-50m-raichur-2026/unit1-reactor.jpg", "caption": "Reactor room in Unit 1 at Shilpa CDMO, Raichur, India (source: Shilpa CDMO press release image)"},
            {"h": "Beyond GLP-1s, the bet is on complex peptide chemistry"},
            {"p": "The expanded platform supports SPPS, liquid-phase peptide synthesis (LPPS) and hybrid SPPS plus LPPS routes across linear, cyclic and branched peptides, including unnatural and D-amino acids, lipidation, conjugation and radioligand peptides. The wider 34-acre campus also handles APIs, commercial linkers, HPAPIs across OEB 1-6 and peptide-drug conjugates, backed by a centralised distributed control system with integrated PAT and UV monitoring."},
            {"quote": "Peptides are becoming one of the most important areas of pharmaceutical development, but the opportunity goes well beyond current GLP-1 demand. Innovator pipelines in oncology and rare diseases are producing increasingly sophisticated molecules and conjugates that require much greater expertise in route design, synthesis, purification and scale-up.", "by": "Keshav Bhutada, CEO of Shilpa CDMO (company press release)"},
            {"p": "Senior Vice President of CDMO Services Dipak Kalita added that longer peptides may shift from solid-phase synthesis to a hybrid fragment-based route as volumes grow, underlining why multi-route flexibility matters more than reactor volume alone. Shilpa CDMO launched in October 2026 as a dedicated complex-molecule brand of Shilpa Pharma Lifesciences, making this expansion its first major capacity move as a standalone brand."},
            {"table": {
                "caption": "Recent peptide commercial-capacity moves in China, Korea and India",
                "head": ["Company", "Recent move", "Disclosed scale", "Strategic focus"],
                "rows": [
                    ["Shilpa CDMO (India)", "Raichur Unit-I phased expansion; first commercial line due 12/2026", "10 kL SPPS added; first line up to 1 tonne/year; six parallel cGMP lines at completion", "GLP-1 plus complex peptides; Indian tonne-scale platform"],
                    ["Asymchem (China)", "Tianjin new-modality project", "CNY 3.5bn investment; CNY 5.5bn across two deals in eight months", "TIDES capacity build-out"],
                    ["Samsung Biologics (Korea)", "Tender offer for peptide leader PolyPeptide", "97.66% of shares secured on 2 Nov 2026", "Biologics major entering peptides"],
                    ["WuXi AppTec (China)", "Ongoing TIDES integrated capacity expansion", "See CXDMO's T6 modality landscape report", "One-stop CRDMO service premium"]
                ],
                "notes": "Disclosure bases differ (capex, reactor volume, equity share) and cannot be converted into a single capacity unit; all figures from company announcements and prior CXDMO coverage."
            }},
            {"h": "The real test after capacity lands"},
            {"p": "The boundaries matter: Shilpa has not named customers, programmes or committed volumes, and has given no timeline for the later 2 kL, 3 kL and 5 kL reactors; the description of one of India's largest multi-tonne peptide capacities is the company's own characterisation. As Chinese, Korean and Indian peptide capacity comes online in overlapping windows, competition will shift from whether a company owns tonne-scale reactors to whether impurity control, purification yield and US/EU regulatory compliance hold up consistently. That matches our earlier conclusions on the two peptide businesses and the second half of the GLP-1 capacity race."},
            {"links": [
                {"text": "The second half of the GLP-1 gold rush: from tonne-scale capacity to compliance", "id": "peptide-glp1-cdmo-2026"},
                {"text": "Two peptide businesses: API price war versus TIDES service premium", "id": "peptide-two-businesses-2026"},
                {"text": "Post-Q3 gold map: capacity and key data across new modalities", "id": "cxdmo-modality-landscape-2026"}
            ]},
            {"faq": [
                {"q": "How do 10 kL of SPPS capacity and one tonne per year relate?", "a": "They are different measures. 10 kL is the phased addition of total SPPS reactor volume, while one tonne per year is the design ceiling of the first commercial line (500 L + 1,000 L reactors). Timelines and output for later reactors have not been disclosed."},
                {"q": "Why does the company emphasise purification equipment?", "a": "For long-chain and complex peptides, crude impurity profiles and preparative chromatography throughput often become the bottleneck before synthesis capacity. The first line adds two 2-metre DAC columns, 10,000 L/h preparative HPLC, 1,000 L/h nanofiltration and a 1,000 L lyophiliser."},
                {"q": "What are the attraction and risk of Indian peptide capacity for global buyers?", "a": "The attraction is cost, delivery speed and an established API export base; the risk is whether analytical quality, impurity control and regulatory compliance meet US/EU expectations consistently, and whether undisclosed anchor orders can support later reactor phases."}
            ]}
        ]
    }
}


def find_close(src, open_idx, open_ch, close_ch):
    depth = 0
    j = open_idx
    while j < len(src):
        c = src[j]
        if c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise ValueError("no close found")


def insert_at_end(src, marker, inner):
    base = src.index(marker)
    open_idx = base + len(marker) - 1
    open_ch = src[open_idx]
    close_ch = ']' if open_ch == '[' else '}'
    close = find_close(src, open_idx, open_ch, close_ch)
    pre = src[:close].rstrip()
    if pre.endswith(','):
        pre = pre[:-1]
    return pre + ',\n' + inner + '\n' + src[close:]


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)


def main():
    zh = 'content.py'
    en = 'content_en.py'
    s = open(zh, encoding='utf-8').read()
    for a in ZH_ENTRIES:
        s = insert_at_end(s, 'ARTICLES = [', dump(a))
    open(zh, 'w', encoding='utf-8').write(s)

    s = open(en, encoding='utf-8').read()
    for aid, a in EN_ENTRIES.items():
        inner = '    ' + json.dumps(aid, ensure_ascii=False) + ': ' + dump(a).replace('\n', '\n    ')
        s = insert_at_end(s, 'ARTICLES_EN = {', inner)
    open(en, 'w', encoding='utf-8').write(s)
    print('Appended', len(ZH_ENTRIES), 'ZH and', len(EN_ENTRIES), 'EN entries.')


if __name__ == '__main__':
    main()
