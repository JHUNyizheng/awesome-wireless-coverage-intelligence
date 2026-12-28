# Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources

[English](README.md) · [快速入门](tutorials/getting_started_zh.md) · [复核协议](tutorials/reproducibility_protocol.md)

本仓库是匿名综述《从二维到三维的无线电地图估计：方法、基准与开放资源》的配套索引。研究问题沿同一街区从道路、楼顶延伸至低空航线。仓库地址沿用原有名称，收录元数据、原始入口、读图教程和核验脚本。

## 从飞行高度追溯到评价证据

[按高度带浏览](resources/receiver_bands.md) · [24 条实验与资料记录](resources/height_evidence.csv) · [逐条数值与归属](resources/height_results.csv) · [汇总](resources/height_counts.csv)

v0.3.0 在 v0.2.0 的基础上增加 14 篇已发表文献。先区分在哪个高度采集、拟合时看过哪些数据、是否单独报告了各层结果。地面参考另列，下段为 [0,120) 米，中段为 [120,300) 米，上段为 [300,600] 米。区间用于整理研究，不作为空域规则。起飞点相对高度不能自动换算为当地离地高度。

93 个摘录值中，54 个对应具体高度的估计结果，地面、下段、中段和上段分别有 8、30、15、1 个。上段这一项是预印本在 400 米报告的相对 PSNR 增益。另有 6 个网络覆盖率和 33 个未按单一高度归类的结果。每项数值只计一次，同一论文可贡献多项。

[按评估协议关联材料](resources/height_results.csv)后，来自 5 篇研究的 54 个分高度估计值中，49 个只关联到许可未明的材料，4 个未匹配到材料，1 个只关联到受限数据。两个采用 SpectrumNet 的研究就提供了 39 个值。这些数字不能当作 54 次独立发布。

以接收高度变化为主的 34 篇论文中，12 篇可关联到 20 项不同材料，5 篇至少关联一项明确开放的材料。本组按论文的主要用途划分。上面的实验清单还包括航线、仿真和应用案例，两者分母不同。

## 从哪看起

- [按接收高度与验证任务浏览](resources/height_tests.md) · [逐篇用途和边界](resources/receiver_height_matrix.csv) · [62 条作者稿比对](resources/version_matches.csv)
- [文献数值核算](scripts/compare_reported.py) · [三幅图的计算说明](tutorials/reproducibility_protocol.md) · [本地复算代码](scripts/check_examples.py)
- [166 篇论文及预印本](resources/papers.md) · [筛选记录](resources/screening.csv) · [原始 210 条编码](resources/core_coding_matrix.csv)
- [数据集](resources/datasets.md) · [代码](resources/code.md) · [模型与权重](resources/models.md) · [本地演示](resources/demos.md) · [评估步骤](resources/protocols.md)
- [30 个基准族](resources/cards/README.md) · [19 组实验协议](resources/benchmark_result_card_ledger.md) · [93 个摘录值](resources/reported_values.csv) · [作者版定位](resources/source_versions.csv)
- [低空采样](resources/low_altitude_3d_coverage.md) · [教学算例的来源与校验值](resources/teaching_inputs.csv) · [字段说明](resources/artifact_index.md)

例如，SpectrumNet 的一项对照在每个目标平面抽取 50 个点，RadioLAM 在三个平面合计抽取 50 个点。两者的预算不同。比较时还须分清目标街区缺少整层和训练阶段从未出现该高度。可从 [RadioLAM 卡片](resources/cards/radiolam.md) 开始。

## 2026 年 12 月 28 日的三个分母

单位 | 记录结果 | 解释边界
---|---|---
论文 | 原 210 条保留 110 条，另补 56 条。166 篇中 49 篇匹配到材料，其中 48 篇有公开入口，41 篇有直接发布关联，21 篇关联至少一项明确开放的材料。 | 其余 117 篇为待核实。DOI 可解析不等于全文开放。
独立材料 | 55 个入口对应 109 条记录：数据 37、代码 31、模型 12、演示 6、评估流程 23。其中明确开放 40、受限 11、许可未明 58。 | 可浏览不能替代再分发许可。六项演示均为本地运行入口。
基准族 | 30 组中 17 组列出数据、代码和评估流程，6 组还列出模型。前三类各有一项开放授权的有 5 组，四类均满足的有 2 组。 | 同一基准族中的文件未必适合复现同一结果。

核对 [136 条关联](resources/relationships.csv)、[独立材料台账](resources/artifact_availability_ledger.csv)、[论文对照表](resources/publication_artifact_alignment.csv)、[复核记录](resources/reproducibility_scorecard.csv) 与 [基准表](resources/benchmark_families.csv)。另有[五个辅助链接](resources/context_only.csv)，供查阅，不计入分母。

[状态说明](resources/open_artifact_taxonomy.md) 区分机器访问、助手检查与人工复核。人工日期留空表示待核实。查看[冻结记录](resources/entry_checks.csv)和[近期链接报告](resources/link_check_latest.md)。没有条目被标为成功复现原论文模型分数。

[许可](LICENSE)只覆盖本仓库原创说明和索引元数据。第三方内容按原始发布方条款处理。仓库不收录论文 PDF、原始测量、数据镜像、模型权重或第三方源码。引用时请说明原文与版本。[发布检查](PUBLISHING.md) · [反馈更正](CONTRIBUTING.md)。此前的广义资源版本可通过 Git 提交 `f77311a` 查阅。
