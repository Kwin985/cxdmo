#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""安全追加 reg12i 三篇新稿（Bicara×药明生物 SEC 8-K / 富士胶片富山青霉素 API / Vetter 临床灌装）。"""
import json

ZH_ENTRIES = [
    {
        "id": "bicara-wuxi-bio-ficerafusp-commercial-2026",
        "date": "2026-12-23",
        "company": "药明生物",
        "category": "公告",
        "title": "药明生物获 Bicara 独家商业化原液订单至 2030：BIOSECURE 条款写进供货协议",
        "summary": "Bicara Therapeutics 12 月 18 日与药明生物签署商业化生产服务协议，12 月 23 日经 SEC 8-K 披露：药明生物成为 ficerafusp alfa 原料药独家生产商至 2030 年 12 月，含绑定季度滚动预测与 BIOSECURE 终止条款。",
        "source": "Bicara Therapeutics SEC Form 8-K（Item 1.01）",
        "source_url": "https://www.sec.gov/Archives/edgar/data/2023658/000202365826000008/bcax-20261218.htm",
        "body": [
            {"lead": "12 月 23 日，临床阶段生物制药公司 Bicara Therapeutics（NASDAQ: BCAX）向美国证券交易委员会提交 8-K，披露其已于 12 月 18 日与药明生物（WuXi Biologics Cayman）签署《商业化生产服务协议》。协议约定：若 ficerafusp alfa（BCA101）获批，药明生物将通过一家或多家关联运营公司生产并供应该品种原料药，并在至 2030 年 12 月期间担任独家生产商。这份文件把「临床阶段绑定 → 商业化独家供货」的合约结构、以及 BIOSECURE 立法风险如何落入实际合同，一次性摆到了公开层面。"},
            {"h": "一份 8-K 揭示的商业化供货结构"},
            {"p": "Bicara 的先导产品 ficerafusp alfa 是一款双功能 EGFR/TGF-β 抗体，主打头颈鳞状细胞癌等实体瘤，目前处于关键性 FORTIFI-HN01 2/3 期试验阶段。8-K 显示，协议自生效日起初始期限六年，除非任一方按约定提前书面通知终止，否则按连续三年一期自动续期；独家供货安排明确覆盖至 2030 年 12 月。与常见「若获批再谈商业供货」的占位条款不同，本次直接锁定商业化原料药生产主体、定价机制与产能承诺。"},
            {"img": "/assets/img/bicara-wuxi-bio-ficerafusp-2026/wuxi-bio-dundalk.jpg", "caption": "药明生物爱尔兰 Dundalk 生物药原液生产基地（官方档案图，非本次协议专属供货现场；来源：药明生物）"},
            {"p": "需求端以季度滚动预测（rolling forecast）运作：Bicara 每季度向药明生物提供未来若干个月的预计采购量，其中一部分构成具有约束力且不可取消的承诺。定价采用基于数量的阶梯机制，并允许按约定周期性调整、成本变动调整及双方商定的生产收率调整；Bicara 还需报销若干转嫁成本与合理费用。这种「部分锁定 + 量价联动」的结构，让 CDMO 在产能排期上有可验证的需求底线，同时保留随放量摊薄单位成本的弹性。"},
            {"h": "BIOSECURE 从政策议题变成合同终止条件"},
            {"quote": "协议可由任一方在若干情形下终止，包括未补救的重大违约、未补救的付款违约、破产、特定监管行动或异议，或因立法、监管或行政原因（包括适用的《BIOSECURE 法案》）导致协议项下服务被禁止。", "by": "Bicara Therapeutics Form 8-K，Item 1.01（2026-12-23）"},
            {"p": "过去一年，BIOSECURE 法案更多以「美国生物安全立法进展」的形式出现在行业讨论与股价波动里；这一次，它被直接写进一份已签署的商业化生产协议的终止条款。需要区分两层含义：其一，条款是双向终止权，并非单方针对药明生物的自动失效开关，触发前提是相关服务因立法/监管/行政原因被实际禁止；其二，它反映跨国药企与 biotech 法务在签署长期独家协议时，已把地缘合规风险前置为标准化条款。这与本站此前梳理的 BIOSECURE 清单倒计时形成延续，也说明合规不确定性正在从「能否签单」转向「合同如何设计退出路径」。"},
            {"table": {
                "caption": "Bicara × 药明生物商业化生产协议关键条款",
                "head": ["条款维度", "8-K 披露内容", "对 CDMO 的含义"],
                "rows": [
                    ["供货范围与排他性", "ficerafusp alfa 原料药（获批后商业用途）；药明生物为独家生产商至 2030 年 12 月", "临床绑定转化为商业化原液独家权利，客户切换供应商成本极高"],
                    ["期限与续期", "自生效日起 6 年；按连续 3 年一期自动续期，除非提前书面通知终止", "长约框架与自动续期提供产能排期可见度"],
                    ["需求承诺", "季度滚动预测，其中一部分为具有约束力且不可取消的承诺", "区别于纯意向预测，形成可入表的采购底线"],
                    ["定价与成本", "基于数量的定价；定期/成本/收率调整；报销转嫁成本与合理费用", "放量摊薄与成本传导并存，收率条款共担工艺风险"],
                    ["退出与合规", "重大违约、付款违约、破产、监管行动，以及含 BIOSECURE 在内的立法/监管/行政禁止情形", "地缘合规风险被前置为合同条款，而非事后争议"]
                ],
                "notes": "来源：Bicara Therapeutics Form 8-K（2026-12-23 提交，事件日 2026-12-18），Item 1.01；完整协议（保密条款遮盖后）拟随 2026 年 10-K 作为附件提交。合同未披露具体金额。"
            }},
            {"h": "从订单结构看药明生物 2027 年的商业化兑现"},
            {"p": "这份协议并不披露合同金额，因此不宜直接折算为收入增量；其价值在于验证「临床阶段原液合作 → 商业化独家供货」的转化链条。结合本站此前记录的药明生物杭州萧山一体化基地收购（原液总产能预计提升约 20%）、爱尔兰 Dundalk 基地年内第二次商业产品 EMA 批准，以及 BD 战略合作升级为首选 CRDMO，可以看到产能、注册与商业订单三条线正在同一时间窗汇合。对客户而言，双功能抗体同时涉及 EGFR 靶向与 TGF-β 配体陷阱，工艺与质量属性复杂，长期锁定单一原液供应商有助于减少后期变更带来的可比性与验证负担。"},
            {"links": [
                {"text": "药明生物收购杭州萧山一体化基地：原液产能提升约 20%", "id": "wuxi-biologics-hangzhou-expansion-2026"},
                {"text": "药明生物爱尔兰基地再获 EMA 批准：54,000 L 原液产能", "id": "wuxi-biologics-ireland-ema-2026"},
                {"text": "BIOSECURE 清单倒计时：全球 CXO 的合规分水岭", "id": "biosecure-bcc-list-countdown-2026"}
            ]},
            {"faq": [
                {"q": "这份协议是否已经产生商业化收入？", "a": "尚未。8-K 明确供货用于获批后的商业化用途，且未披露合同金额。协议确立的是独家生产资格与采购机制，实际收入取决于 ficerafusp alfa 的监管批准与后续订单兑现。"},
                {"q": "BIOSECURE 条款是否意味着协议会自动失效？", "a": "不是自动失效。8-K 将其列为双向终止情形之一，触发前提是协议项下服务因适用的立法、监管或行政原因被实际禁止；条款同时涵盖重大违约、付款违约、破产与特定监管行动等常规终止条件。"},
                {"q": "「季度滚动预测」中的绑定承诺意味着什么？", "a": "Bicara 每季度提供未来若干月的预计采购量，其中一部分构成具有约束力且不可取消的承诺。这不同于纯意向性预测，为 CDMO 提供了可规划的产能底线，其余部分仍随临床与注册进度调整。"}
            ]}
        ]
    },
    {
        "id": "fujifilm-toyama-penicillin-api-2026",
        "date": "2026-12-07",
        "company": "FUJIFILM Toyama Chemical",
        "category": "产能",
        "title": "富士胶片富山建成青霉素 API 新厂：150 吨/年氨苄西林水合物，2028 年供货",
        "summary": "富士胶片富山化学 Plant 240 竣工，四层约 1,500 m²、年产上限 150 吨氨苄西林水合物，与明治 Seika、大冢化学分工构建日本本土 β-内酰胺抗生素一体化供应，目标 2028 年投产。",
        "source": "FUJIFILM Corporation 官方新闻稿",
        "source_url": "https://www.fujifilm.com/jp/en/news/hq/14251",
        "body": [
            {"lead": "12 月 7 日，富士胶片宣布其旗下 FUJIFILM Toyama Chemical 富山第一工厂的青霉素类抗生素原料药新生产设施（Plant 240）竣工。这座四层、约 1,500 平方米的厂房设计年产上限 150 公吨氨苄西林水合物（ampicillin hydrate），足以覆盖日本国内该类中间体的全部需求，目标 2028 年开始供货。它是日本《经济安全保障推进法》将抗生素列为「特定重要物资」后，β-内酰胺类抗生素原料药本土化最具象的一块落地拼图。"},
            {"h": "150 吨/年，补的是 β-内酰胺链条最薄弱的一环"},
            {"p": "日本注射用抗生素以 β-内酰胺类为主，但其上游原料几乎完全依赖进口。日本厚生劳动省已批准由 FUJIFILM Toyama Chemical、明治 Seika Pharma 与大冢化学三方组成的关键抗生素供应保障计划，覆盖氨苄西林钠/舒巴坦钠、哌拉西林钠/他唑巴坦钠两个青霉素复方品种，通过分工建立从起始原料 6-APA 到原料药的一体化本土生产体系。富士胶片新厂承担的正是其中承上启下的中枢中间体——氨苄西林水合物：它既通向氨苄西林钠，也是现有设施扩大哌拉西林水合物产能的起点。"},
            {"img": "/assets/img/fujifilm-toyama-penicillin-api-2026/plant240.jpg", "caption": "FUJIFILM Toyama Chemical 富山第一工厂新建成的 Plant 240 外景（来源：FUJIFILM Corporation 官方新闻稿）"},
            {"p": "官方规格显示，Plant 240 为四层建筑、高约 21 米、总建筑面积约 1,500 平方米，最大年产能 150 公吨；当前进入设备确认（equipment qualification）、工艺验证（process validation）等投产前准备，2028 年开始供应。公司同时利用现有设施提升哌拉西林水合物产能，并增建原料与原料药储备设施，以配合政府推动的库存与稳定供应能力建设。"},
            {"img": "/assets/img/fujifilm-toyama-penicillin-api-2026/penicillin-flow.jpg", "caption": "青霉素类抗生素原料药制造流程：6-APA 经氨苄西林水合物分流至氨苄西林钠/舒巴坦钠与哌拉西林钠/他唑巴坦钠（来源：FUJIFILM Corporation 官方新闻稿）"},
            {"h": "「关键物资回流」与纯商业 CDMO 扩产的逻辑差异"},
            {"p": "与 GLP-1 多肽、ADC 等高毛利创新模态由订单驱动的扩产不同，抗生素中间体的回归由国家安全与供应韧性驱动：投资回报不主要体现在单吨价格，而在于降低断供风险与满足监管认可的供应保障方案。日本已将两个青霉素品种与三个头孢烯品种列为关键物资，并推动从原料到 API 的一体化与储备能力；这与美国通过 CHIPS/生物制造回流、欧洲以 Annex 1 与本土产能强化供应链的方向同构，但政策工具与成本结构各不相同。"},
            {"table": {
                "caption": "近期全球原料药 / 制剂产能回流的三类驱动对照",
                "head": ["案例", "驱动因素", "披露规模与时间表", "商业模式含义"],
                "rows": [
                    ["FUJIFILM Toyama Chemical（日本）", "《经济安全保障推进法》关键物资国产化、三方供应保障计划", "Plant 240：约 1,500 m²、最高 150 吨/年氨苄西林水合物；2028 年供货", "政策保障 + 本土一体化，不以单吨成本竞争为主"],
                    ["FUJIFILM Biotechnologies / 药明康德 Middletown（美国）", "近岸外包与本土交付能力", "Middletown：5 亿美元、174 万平方英尺、约 500 FTE；无菌灌装线 2027 Q4", "商业化订单 + 地缘就近交付双重驱动"],
                    ["Lonza Visp 小分子扩线（瑞士）", "创新小分子管线增长（2026–31 CAGR 约 5%）", "新增 cGMP 生产线与干燥分装中心；2028 年中上线", "商业订单驱动的产能前置"]
                ],
                "notes": "各项目投资主体、口径与统计时点不同，不可直接加总；均取自公司官方公告与本站已收录报道。"
            }},
            {"h": "对全球 CDMO 格局的提示"},
            {"p": "富士胶片此番并非新建独立 CDMO 平台，而是把长期积累的抗生素发酵与合成能力接入国家供应保障体系。它提醒行业：在创新模态吸走大部分资本与叙事的同时，基础抗感染药物的原料药供应链正在被重新定价。对跟踪全球 CDMO 产能的读者而言，判断一国「供应链安全」不能只看生物反应器总升数，还要看关键起始物料、中间体与储备设施是否在同一体系内闭环。"},
            {"links": [
                {"text": "Lonza 扩建 Visp 大规模小分子产能：2028 年中上线", "id": "lonza-visp-small-molecule-2026"},
                {"text": "药明康德美国 Middletown 基地开业：5 亿美元、174 万平方英尺", "id": "wuxi-apptec-middletown-2026"},
                {"text": "全球 vs 中国 CDMO：Q3 增速差与订单转移", "id": "cxdmo-global-vs-china-2026"}
            ]},
            {"faq": [
                {"q": "Plant 240 生产的是原料药还是中间体？", "a": "官方将其定位为氨苄西林水合物（ampicillin hydrate）生产设施，即用于制造氨苄西林钠与哌拉西林水合物等青霉素类原料药的中间体；后者再与舒巴坦钠或他唑巴坦钠组成复方抗生素。"},
                {"q": "150 吨/年是否等于日本青霉素类抗生素的全部需求？", "a": "不是。官方表述是 150 公吨为氨苄西林水合物的最大年产能，足以满足日本国内对氨苄西林水合物的全部需求；日本整体 β-内酰胺抗生素需求还包含其他品种与上游 6-APA。"},
                {"q": "为什么 2026 年竣工却要到 2028 年才供货？", "a": "厂房竣工后仍需完成设备确认（EQ）、工艺验证（PQ）及监管相关的质量体系准备；原料药 cGMP 产线从土建完成到商业供货通常留有 1–2 年验证与放行周期。"}
            ]}
        ]
    },
    {
        "id": "vetter-clinical-fill-finish-2026",
        "date": "2026-12-03",
        "company": "Vetter 斐特",
        "category": "产能",
        "title": "Vetter 临床灌装双线扩产：奥地利每周 5 次无菌灌装、美国 2.85 亿美元新厂 2029 投运",
        "summary": "Vetter 12 月 3 日披露欧美临床生产基地进展：Rankweil 扩建近尾声、每周最多 5 次无菌灌装；Des Plaines 约 15,000 m²、2.85 亿美元新厂进入内部施工，2029 年投运；Skokie 15 年累计 1,800+ 批次。",
        "source": "Vetter Pharma 官方新闻稿",
        "source_url": "https://www.vetter-pharma.com/cn/cdmo/vetter-advances-sites-across-europe-and-the-us-as-clinical-manufacturing-gains-strategic-importance",
        "body": [
            {"lead": "12 月 3 日，德国无菌灌装 CDMO Vetter 斐特同步披露欧洲与美国临床生产基地的进展：奥地利 Rankweil 扩建接近尾声，未来每周最多可开展 5 次无菌灌装作业；美国伊利诺伊州 Des Plaines 约 2.85 亿美元的新临床生产基地主体结构完工、转入内部施工，预计 2029 年投运；同州 Skokie 基地则迎来首次客户灌装 15 周年，累计支持 350 多个项目、1,800 多个批次。在商业化大产能新闻密集的 2026 年，这组动作把焦点拉回早期临床无菌灌装这一高门槛细分市场。"},
            {"h": "临床灌装不是「小规模版商业生产」"},
            {"p": "Rankweil 此次扩建新增第二台高压蒸汽灭菌器、第二台零部件清洗设备与第二个配液区域，升级公用工程系统，并扩充目视检查、实验室、仓储与办公空间及不间断电源（UPS）。官方明确，这些改造将把基地能力提升至每周最多 5 次灌装作业。频繁换产品、换容器、换批次意味着更严的清场与验证负担，因此「独立运营能力 + 工艺灵活性」比单纯增加灌装线更决定临床基地的接单上限。"},
            {"img": "/assets/img/vetter-clinical-fill-finish-2026/des-plaines.jpg", "caption": "Vetter 美国伊利诺伊州 Des Plaines 新临床生产基地建设现场航拍（来源：Vetter Pharma International GmbH）"},
            {"p": "美国端，Des Plaines 新基地建筑面积约 15,000 平方米（约 16 万平方英尺），总投资约 2.85 亿美元，目前建筑主体完工，实验室、仓储与洁净室进入内部施工准备，计划 2029 年投入运营，届时承接并迁出 Skokie 现有临床业务。Skokie 自 2011 年首次为客户灌装以来，已为超过 350 个活性成分、1,800 多个灌装批次提供支持，构成 Vetter 美国早期临床服务的历史履历。"},
            {"quote": "临床生产是我们服务组合不可或缺的重要组成部分，也是我们持续推进战略发展的重点领域。通过整合不同基地的专业经验，并进一步协调和优化各项流程，我们正在增强自身能力，以便在产品开发的关键阶段为客户提供支持，助力其复杂注射剂候选药物逐步迈向商业化。", "by": "Dr. Claus Feußner，Vetter 研发服务高级副总裁（2026-12-03 官方新闻稿）"},
            {"h": "把 2.85 亿美元、4.8 亿欧元放进同一张投资表"},
            {"p": "Des Plaines 并非孤立项目。Vetter 在 2026 年 1 月宣布于德国萨尔州萨尔路易新建商业化生产基地，首期约 4.8 亿欧元、2031 年投运，5 月举行奠基；两项连同欧美现有基地升级均纳入总额约 15 亿欧元的投资计划。一端是服务早期管线、随项目数波动的临床灌装，另一端是绑定上市品种的长周期商业化产能，Vetter 用双轨投资维持从 IND 到 NDA 的同一质量体系，降低客户在临床到商业交接时的技术转移成本。"},
            {"table": {
                "caption": "Vetter 欧美临床与商业化基地建设进度（截至 2026-12-03）",
                "head": ["基地", "定位", "披露规模 / 能力", "节点"],
                "rows": [
                    ["Rankweil（奥地利）", "欧洲临床无菌灌装", "扩建后每周最多 5 次灌装作业；新增第二台灭菌器、配液区、UPS 等", "扩建接近尾声，转入工艺优化"],
                    ["Skokie（美国伊利诺伊州）", "美国早期临床灌装", "首次客户灌装 15 周年；350+ 项目、1,800+ 批次", "业务将逐步迁至 Des Plaines"],
                    ["Des Plaines（美国伊利诺伊州）", "新建美国临床生产基地", "约 15,000 m²、约 2.85 亿美元", "主体完工、内部施工；2029 年运营"],
                    ["Saarlouis（德国萨尔州）", "新建商业化注射剂基地", "首期约 4.8 亿欧元；纳入总额约 15 亿欧元投资计划", "2026 年 5 月奠基；2031 年投运"]
                ],
                "notes": "来源：Vetter 2026-12-03、2026-05-13、2026-01-29 官方新闻稿；面积与投资额均为公司披露口径。"
            }},
            {"h": "为什么临床灌装产能正在变紧"},
            {"p": "复杂注射剂（多肽、ADC、双抗与高浓度制剂）在早期管线中的占比上升，直接推高了对无菌灌装、目视检查与冷链包装的差异化需求；而小批量、多批次的生产模式难以靠大规模商业化产线顺带消化。本站此前报道的 SCHOTT Pharma 入股小批量灌装 CDMO PSM、康龙化成加码新加坡制剂产能，与 Vetter 的欧美临床扩产指向同一个判断：制剂与灌装已从配套工序升级为独立竞争壁垒。差别在于，Vetter 押注的是「临床到商业同一体系」的连续性，PSM 则主打超小批量与极低损耗。"},
            {"links": [
                {"text": "肖特医药入股 PSM 45%：小批量无菌灌装成高价值生物药瓶颈", "id": "schott-pharma-psm-45pct-2026"},
                {"text": "康龙化成加码新加坡大士制剂 CDMO：股权与投入期账本", "id": "pharmaron-singapore-pharmagend-2026"},
                {"text": "苏州博腾通过欧盟 QP 审计：CGT 四大模态与 Annex 1 门槛", "id": "porton-suzhou-eu-qp-2026"}
            ]},
            {"faq": [
                {"q": "Rankweil「每周最多 5 次灌装作业」应如何理解？", "a": "这是官方对扩建后灌装作业频次的上限描述，并非固定排产或年产能数字。它反映的是在增加灭菌器、配液区、目视检查与公用工程后，基地承接多批次、多产品临床灌装的灵活性上限。"},
                {"q": "Des Plaines 新厂投产后 Skokie 基地会关闭吗？", "a": "按 Vetter 2025 年奠基公告披露，Des Plaines 新临床基地 2029 年底全面投产后，将把目前位于 Skokie 的临床业务迁至新址；公司未在此次 12 月 3 日更新中改变该时间表。"},
                {"q": "临床灌装与商业化灌装的核心差异是什么？", "a": "临床灌装以小批量、多品种、频繁换线为特征，对清场验证、排期弹性与工艺转移速度要求更高；商业化灌装则围绕单一品种的大批量稳定供货与单位成本优化。Vetter 通过临床与商业化基地同步投资，试图让客户在两阶段之间保持同一质量体系。"}
            ]}
        ]
    }
]

EN_ENTRIES = {
    "bicara-wuxi-bio-ficerafusp-commercial-2026": {
        "title": "WuXi Biologics Wins Exclusive Commercial Drug Substance Order from Bicara Through 2030",
        "summary": "Bicara Therapeutics' SEC Form 8-K reveals a 18 Dec commercial manufacturing agreement naming WuXi Biologics as exclusive ficerafusp alfa drug substance maker through Dec 2030, with binding forecasts and a BIOSECURE termination clause.",
        "source": "Bicara Therapeutics SEC Form 8-K (Item 1.01)",
        "source_url": "https://www.sec.gov/Archives/edgar/data/2023658/000202365826000008/bcax-20261218.htm",
        "body": [
            {"lead": "On 23 December 2026, clinical-stage biopharma Bicara Therapeutics (NASDAQ: BCAX) filed a Form 8-K with the US SEC disclosing that it entered into a Commercial Manufacturing Services Agreement with WuXi Biologics (Cayman) Inc. on 18 December. Under the agreement, if ficerafusp alfa (BCA101) is approved, WuXi Biologics will manufacture and supply the drug substance for commercial use and serve as Bicara's exclusive drug substance manufacturer through December 2030. The filing puts both the clinical-to-commercial contracting structure and the place of BIOSECURE legislation in an executed supply contract on the public record."},
            {"h": "What the 8-K reveals about commercial supply"},
            {"p": "Bicara's lead asset ficerafusp alfa is a bifunctional EGFR/TGF-beta antibody in development for solid tumours including head and neck squamous cell carcinoma, currently in the pivotal Phase 2/3 FORTIFI-HN01 trial. The agreement has an initial term of six years from its effective date and automatically renews for successive three-year periods unless terminated earlier by advance written notice; the exclusivity runs explicitly through December 2030. Rather than a placeholder clause deferring commercial terms until approval, this agreement fixes the commercial drug substance manufacturer, pricing mechanism and capacity commitments up front."},
            {"img": "/assets/img/bicara-wuxi-bio-ficerafusp-2026/wuxi-bio-dundalk.jpg", "caption": "WuXi Biologics' Dundalk, Ireland biologics drug substance site (official archive photo; not the dedicated manufacturing site for this agreement; source: WuXi Biologics)"},
            {"p": "Demand is managed through rolling quarterly forecasts covering expected order volumes over a specified number of months, with a portion of each forecast constituting a binding and non-cancellable commitment. Pricing is volume-based and subject to specified periodic, cost-based and agreed manufacturing-yield adjustments; Bicara also reimburses certain pass-through costs and reasonable expenses. That partly locked, volume-linked design gives the CDMO a verifiable demand floor while allowing unit economics to improve as volumes scale."},
            {"h": "BIOSECURE moves from policy debate to contract termination clause"},
            {"quote": "The agreement may be terminated by either party upon certain additional conditions, including uncured material breach, uncured payment default, insolvency, certain regulatory actions or objections, or if the services are prohibited by legislative, regulatory or executive reasons, including the BIOSECURE Act, if applicable.", "by": "Bicara Therapeutics Form 8-K, Item 1.01 (23 Dec 2026)"},
            {"p": "Over the past year BIOSECURE has largely appeared in industry discussion as a legislative timeline and a share-price driver. Here it is written directly into a signed commercial supply agreement as a termination condition. Two distinctions matter: the clause is a mutual termination right, not an automatic fail-switch aimed solely at WuXi Biologics, and it is triggered only if the services are actually prohibited on legislative, regulatory or executive grounds. It signals that legal teams at global biotech companies now price geopolitical compliance risk into long-term exclusive contracts up front, turning the question from whether a deal can be signed into how an exit path is structured. This continues the compliance thread tracked in our BIOSECURE countdown coverage."},
            {"table": {
                "caption": "Key terms of the Bicara x WuXi Biologics commercial manufacturing agreement",
                "head": ["Term", "8-K disclosure", "Implication for the CDMO"],
                "rows": [
                    ["Scope and exclusivity", "Ficerafusp alfa drug substance for commercial use if approved; WuXi Biologics exclusive through Dec 2030", "Clinical binding converted into commercial DS exclusivity with high switching costs"],
                    ["Term and renewal", "Six-year initial term; automatic three-year renewals unless advance written notice", "Long-horizon framework improving capacity planning visibility"],
                    ["Demand commitment", "Quarterly rolling forecasts, part of each binding and non-cancellable", "More than an indicative forecast; creates a contractual volume floor"],
                    ["Pricing and costs", "Volume-based pricing with periodic, cost and yield adjustments; pass-through cost reimbursement", "Volume dilution paired with cost pass-through and shared yield risk"],
                    ["Exit and compliance", "Material breach, payment default, insolvency, regulatory actions, and legislative or executive prohibition including BIOSECURE", "Geopolitical risk priced into the contract rather than left to post-hoc dispute"]
                ],
                "notes": "Source: Bicara Therapeutics Form 8-K filed 23 Dec 2026 (event date 18 Dec 2026), Item 1.01. The full agreement with confidential terms redacted is intended to be filed as an exhibit to the 2026 Form 10-K. No contract value was disclosed."
            }},
            {"h": "Reading the deal against WuXi Biologics' 2027 commercial ramp"},
            {"p": "No contract value is disclosed, so the agreement should not be converted directly into a revenue estimate. Its significance is that it validates the conversion from clinical-stage drug substance collaboration to exclusive commercial supply. Set alongside WuXi Biologics' acquisition of the Hangzhou Xiaoshan integrated site (drug substance capacity expected to rise about 20%), a second EMA approval for commercial manufacture at its Dundalk, Ireland site, and the upgraded BD strategic partnership, capacity, regulatory approvals and commercial orders are converging in the same window. For a client, a bifunctional antibody combining EGFR targeting with a TGF-beta ligand trap carries complex process and quality attributes, making a single long-term drug substance supplier attractive for avoiding late-stage comparability and validation work."},
            {"links": [
                {"text": "WuXi Biologics acquires Hangzhou Xiaoshan integrated site, lifting DS capacity ~20%", "id": "wuxi-biologics-hangzhou-expansion-2026"},
                {"text": "WuXi Biologics Ireland site wins second EMA approval with 54,000 L DS capacity", "id": "wuxi-biologics-ireland-ema-2026"},
                {"text": "BIOSECURE watchlist countdown: a compliance fork for global CXOs", "id": "biosecure-bcc-list-countdown-2026"}
            ]},
            {"faq": [
                {"q": "Is this agreement already generating commercial revenue?", "a": "No. The 8-K states that WuXi Biologics will manufacture and supply the drug substance for commercial use if approved, and no contract value is disclosed. The agreement establishes exclusivity and purchasing mechanics; revenue depends on regulatory approval and subsequent orders."},
                {"q": "Does the BIOSECURE clause make the agreement automatically void?", "a": "No. It is listed as one of several mutual termination conditions, triggered if the services are prohibited by applicable legislative, regulatory or executive reasons. The clause also covers standard grounds such as uncured material breach, payment default, insolvency and specific regulatory actions."},
                {"q": "What does a binding portion of quarterly rolling forecasts mean?", "a": "Bicara provides rolling quarterly forecasts of expected volumes over a set number of months, and part of each forecast is binding and non-cancellable. That gives the CDMO a contractual capacity floor while the remainder flexes with clinical and regulatory progress."}
            ]}
        ]
    },
    "fujifilm-toyama-penicillin-api-2026": {
        "title": "FUJIFILM Completes Penicillin API Plant in Toyama: 150 Tonnes/Year of Ampicillin Hydrate for 2028 Supply",
        "summary": "FUJIFILM Toyama Chemical's new Plant 240 is a four-storey, ~1,500 sqm facility with up to 150 tonnes/year of ampicillin hydrate capacity, anchoring Japan's domestic beta-lactam antibiotic supply chain under its Economic Security Promotion Act.",
        "source": "FUJIFILM Corporation",
        "source_url": "https://www.fujifilm.com/jp/en/news/hq/14251",
        "body": [
            {"lead": "On 7 December 2026, FUJIFILM Corporation celebrated the completion of a new penicillin antibiotic API facility, Plant 240, at the Toyama First Factory of FUJIFILM Toyama Chemical. The four-storey, approximately 1,500-square-metre plant has a maximum annual capacity of 150 metric tonnes of ampicillin hydrate, enough to meet Japan's total domestic demand for that intermediate, with supply targeted to begin in 2028. It is the most concrete capacity landmark yet in Japan's onshoring of beta-lactam antibiotic APIs under the Economic Security Promotion Act."},
            {"h": "150 tonnes a year fills the weakest link in the beta-lactam chain"},
            {"p": "Beta-lactam antibiotics account for most injectable antibiotics used in Japan, yet the raw materials for making them rely almost entirely on imports. Japan's Ministry of Health, Labour and Welfare has approved a supply assurance plan jointly submitted by FUJIFILM Toyama Chemical, Meiji Seika Pharma and Otsuka Chemical covering two penicillin antibiotics: ampicillin sodium/sulbactam sodium and piperacillin sodium/tazobactam sodium. Through a division of labour among the three companies, the partners are building an integrated domestic production system from starting material 6-APA through APIs. Plant 240 sits at the hinge of that chain, producing ampicillin hydrate, which feeds both ampicillin sodium and expanded piperacillin hydrate output at existing facilities."},
            {"img": "/assets/img/fujifilm-toyama-penicillin-api-2026/plant240.jpg", "caption": "Newly completed Plant 240 at FUJIFILM Toyama Chemical's Toyama First Factory (source: FUJIFILM Corporation)"},
            {"p": "Official specifications describe a four-storey building roughly 21 metres high with about 1,500 square metres of floor area and a maximum annual capacity of 150 metric tonnes. Equipment qualification and process validation are now under way, with manufacturing operations targeted for 2028. The company is also expanding piperacillin hydrate capacity at existing facilities and adding storage for stockpiling raw materials and APIs, supporting the government's push for domestic production and reserve capability."},
            {"img": "/assets/img/fujifilm-toyama-penicillin-api-2026/penicillin-flow.jpg", "caption": "Penicillin antibiotic API manufacturing flow: 6-APA to ampicillin hydrate, then to ampicillin sodium/sulbactam sodium and piperacillin sodium/tazobactam sodium (source: FUJIFILM Corporation)"},
            {"h": "Critical-material onshoring follows a different logic from commercial CDMO capex"},
            {"p": "Unlike capacity expansions in high-margin modalities such as GLP-1 peptides or ADCs, which are driven by customer orders, the return on antibiotic intermediate onshoring is framed around supply resilience and national security rather than per-kilogram pricing. Japan has designated two penicillin and three cephem antibiotics as critical materials and is promoting integrated raw-material-to-API production plus stockpiling. That parallels US nearshoring and Europe's Annex 1 and domestic-capacity push, though the policy instruments and cost structures differ."},
            {"table": {
                "caption": "Three drivers behind recent API and drug product capacity onshoring",
                "head": ["Case", "Driver", "Disclosed scale and timeline", "Commercial implication"],
                "rows": [
                    ["FUJIFILM Toyama Chemical (Japan)", "Economic Security Promotion Act; three-party supply assurance plan", "Plant 240: ~1,500 sqm, up to 150 t/year ampicillin hydrate; supply from 2028", "Policy-backed domestic integration rather than unit-cost competition"],
                    ["WuXi AppTec Middletown (US)", "Nearshoring and local delivery capability", "USD 500m, 1.74m sq ft, ~500 FTEs; sterile fill-finish in Q4 2027", "Commercial orders plus geographic proximity"],
                    ["Lonza Visp small-molecule expansion (Switzerland)", "Innovative small-molecule pipeline growth (~5% CAGR 2026-31)", "New cGMP line plus drying and dispensing centre; online mid-2028", "Order-driven advance capacity reservation"]
                ],
                "notes": "Investment entities, reporting bases and disclosure dates differ; figures are not additive. All taken from official announcements and prior CXDMO coverage."
            }},
            {"h": "What this means for the CDMO capacity map"},
            {"p": "FUJIFILM is not building a stand-alone CDMO platform here; it is plugging decades of antibiotic fermentation and synthesis expertise into a national supply assurance scheme. The signal for readers tracking global CDMO capacity is that essential anti-infective supply chains are being repriced even as innovative modalities absorb most of the capital and narrative. Assessing a country's supply security requires looking beyond total bioreactor litres to whether key starting materials, intermediates and stockpiles close the loop inside one system."},
            {"links": [
                {"text": "Lonza expands large-scale small-molecule cGMP capacity in Visp for mid-2028", "id": "lonza-visp-small-molecule-2026"},
                {"text": "WuXi AppTec opens USD 500m Middletown site, its largest in the US", "id": "wuxi-apptec-middletown-2026"},
                {"text": "Global vs China CDMO: Q3 growth gap and order shifts", "id": "cxdmo-global-vs-china-2026"}
            ]},
            {"faq": [
                {"q": "Does Plant 240 make an API or an intermediate?", "a": "FUJIFILM describes it as a facility for ampicillin hydrate, an intermediate used to produce ampicillin sodium and piperacillin hydrate, which in turn feed the two penicillin combination APIs covered by the supply assurance plan."},
                {"q": "Does 150 tonnes a year cover all of Japan's penicillin antibiotic demand?", "a": "No. The official statement is that up to 150 metric tonnes of ampicillin hydrate is sufficient to meet Japan's total domestic demand for that intermediate. Overall beta-lactam demand includes other products and upstream 6-APA."},
                {"q": "Why is supply starting in 2028 if the plant is complete in 2026?", "a": "After building completion, an API cGMP facility still needs equipment qualification, process validation and quality-system readiness before commercial release, typically a one-to-two-year window."}
            ]}
        ]
    },
    "vetter-clinical-fill-finish-2026": {
        "title": "Vetter Expands Clinical Fill-Finish on Both Sides of the Atlantic: Five Weekly Runs in Austria, USD 285m US Site by 2029",
        "summary": "Vetter's 3 December update reports Rankweil nearing completion at up to five aseptic filling runs per week, USD 285m Des Plaines clinical site moving indoors for 2029 operation, and 15 years / 1,800+ batches at Skokie.",
        "source": "Vetter Pharma",
        "source_url": "https://www.vetter-pharma.com/en/news/were-making-progress-updates-from-our-clinical-sites/",
        "body": [
            {"lead": "On 3 December 2026, German aseptic fill-finish CDMO Vetter reported progress across its European and US clinical manufacturing sites: the Rankweil expansion in Austria is nearing completion and will support up to five aseptic filling runs per week; the roughly USD 285 million new clinical site in Des Plaines, Illinois has completed its building shell and entered interior fit-out for 2029 operation; and the Skokie, Illinois site marked 15 years since its first customer filling run, with more than 350 projects and 1,800 batches. In a year dominated by large commercial-capacity announcements, the update puts early-stage sterile fill-finish back in focus."},
            {"h": "Clinical fill-finish is not a small-scale version of commercial production"},
            {"p": "The Rankweil expansion adds a second autoclave, a second parts washer, a second compounding area and upgraded utility systems, alongside more room for visual inspection, laboratories, storage and offices plus an uninterruptible power supply. Vetter states these upgrades will allow up to five filling runs per week. Frequent product, container and batch changeovers impose far heavier cleaning and validation burdens than long commercial campaigns, so operational independence and scheduling flexibility set the ceiling on clinical-site throughput more than line count alone."},
            {"img": "/assets/img/vetter-clinical-fill-finish-2026/des-plaines.jpg", "caption": "Aerial view of construction at Vetter's new clinical manufacturing site in Des Plaines, Illinois (source: Vetter Pharma International GmbH)"},
            {"p": "In the United States, the Des Plaines facility covers approximately 15,000 square metres (about 160,000 square feet) with an investment of roughly USD 285 million. With the shell complete, preparations are under way for specialised laboratory and warehouse areas and clean rooms; operations are planned for 2029, when the site will absorb and relocate the Skokie clinical business. Since its first customer filling run in November 2011, Skokie has supported more than 350 active ingredients and over 1,800 filling batches."},
            {"quote": "Clinical manufacturing is a core element of our service offering, and we are continuing to invest in its development. By sharing expertise across our sites and bringing our processes into closer alignment, we can support our customers more effectively during a critical stage of product development and help guide complex injectable drug candidates on their path to commercialization.", "by": "Dr. Claus Feussner, Senior Vice President Development Service, Vetter (3 Dec 2026)"},
            {"h": "Placing USD 285 million and EUR 480 million on one investment map"},
            {"p": "Des Plaines is not a standalone project. In January 2026 Vetter announced a new commercial manufacturing site in Saarlouis, Saarland, with a first phase of about EUR 480 million and operations targeted for 2031, followed by a groundbreaking in May; both sit within an overall investment programme of roughly EUR 1.5 billion across US and European sites. One track serves early-stage pipelines with project-volume variability, the other serves long-cycle commercial supply for launched products. Running both lets Vetter keep a client in a single quality system from IND through NDA and limits tech transfer at the clinical-to-commercial handover."},
            {"table": {
                "caption": "Vetter clinical and commercial site progress as of 3 December 2026",
                "head": ["Site", "Role", "Disclosed scale or capability", "Milestone"],
                "rows": [
                    ["Rankweil (Austria)", "European clinical aseptic fill-finish", "Up to five filling runs per week after expansion; second autoclave, compounding area, UPS and more inspection/lab space", "Expansion nearing completion; focus shifting to process optimisation"],
                    ["Skokie (Illinois, US)", "US early-stage clinical fill-finish", "15th anniversary of first customer run; 350+ projects and 1,800+ batches", "Clinical operations to relocate to Des Plaines"],
                    ["Des Plaines (Illinois, US)", "New US clinical manufacturing site", "Approximately 15,000 sqm; ~USD 285 million investment", "Shell complete, interior fit-out; operations in 2029"],
                    ["Saarlouis (Saarland, Germany)", "New commercial injectable site", "First phase ~EUR 480 million; part of ~EUR 1.5bn investment programme", "Groundbreaking May 2026; operations in 2031"]
                ],
                "notes": "Sources: Vetter official releases of 3 Dec 2026, 13 May 2026 and 29 Jan 2026; areas and investments are company-reported figures."
            }},
            {"h": "Why clinical fill-finish capacity is tightening"},
            {"p": "Complex injectables, including peptides, ADCs, bispecifics and high-concentration formulations, now make up a larger share of early pipelines, raising demand for differentiated aseptic filling, visual inspection and cold-chain packaging. Small-batch, multi-batch campaigns cannot simply be absorbed by large commercial lines. SCHOTT Pharma's 45% stake in boutique fill-finish CDMO PSM and Pharmaron's Singapore drug-product expansion point to the same conclusion as Vetter's transatlantic build-out: formulation and fill-finish have become standalone competitive moats. The difference is that Vetter bets on continuity from clinical to commercial within one quality system, while PSM specialises in ultra-small batches with minimal product loss."},
            {"links": [
                {"text": "SCHOTT Pharma takes 45% of PSM: small-batch aseptic fill-finish becomes the bottleneck", "id": "schott-pharma-psm-45pct-2026"},
                {"text": "Pharmaron's Singapore PharmaGend equity increase and investment ledger", "id": "pharmaron-singapore-pharmagend-2026"},
                {"text": "Suzhou Porton clears EU QP audit across four modalities", "id": "porton-suzhou-eu-qp-2026"}
            ]},
            {"faq": [
                {"q": "How should 'up to five filling runs per week' at Rankweil be interpreted?", "a": "It is the official upper bound on filling-run frequency after expansion, not a fixed schedule or an annual capacity figure. It reflects greater flexibility to handle multi-batch, multi-product clinical campaigns after adding autoclave, compounding, inspection and utility capacity."},
                {"q": "Will Skokie close once Des Plaines opens?", "a": "According to Vetter's 2025 groundbreaking announcement, the new Des Plaines clinical facility is expected to be fully operational by late 2029 and will subsequently relocate the Skokie clinical business. The 3 December 2026 update did not change that timeline."},
                {"q": "What is the difference between clinical and commercial fill-finish?", "a": "Clinical fill-finish centres on small batches, many products and frequent changeovers, demanding rigorous line clearance, scheduling agility and fast tech transfer; commercial fill-finish optimises stable large-batch supply and unit cost. Vetter invests in both tracks to keep customers in one quality system."}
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
    zh, en = 'content.py', 'content_en.py'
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
