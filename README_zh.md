# Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources

[English](README.md) · [快速入门](tutorials/getting_started_zh.md) · [复核协议](tutorials/reproducibility_protocol.md)

本仓库是匿名综述《从二维到三维的无线电地图估计：方法、基准与开放资源》的配套索引。研究问题沿同一街区从道路、楼顶延伸至低空航线。仓库地址沿用原有名称，收录元数据、原始入口、读图教程和核验脚本。

## 从飞行高度追溯到评价证据

[按高度带浏览](resources/receiver_bands.md) · [42 条实验与资料记录](resources/height_evidence.csv) · [逐条数值与归属](resources/height_results.csv) · [汇总](resources/height_counts.csv)

**v0.4.0** 已纳入[新增 16 篇研究](resources/extension_audit.csv)（14 篇期刊或杂志论文、2 篇预印本），共 182 篇。两项研究的判读限于摘要。[编号对照表](resources/reference_crosswalk.csv)逐篇记录正文、图、表中的引用位置和上一版编号。

新增论文中有 3 篇能确认相关材料。[Agile 5G](resources/cards/agile5g.md) 的两组场景归入同一个 CC BY 4.0 数据集。[澳门试验](resources/cards/macaopife.md)的数据需申请。[天线方向图研究](resources/cards/aerpaw.md)关联两项已有测量数据；新增登记 LTE 后处理和方向图绘制两项代码，未核实单独的软件许可。其余 13 篇尚未确认配套材料。详见[核验边界](resources/extension.md)。

22 项协议对应 100 个摘录值。其中 **6 篇研究提供 56 个逐高度估计值**：地面参考 8 个，低段 [0,120) 米 30 个，中段 [120,300) 米 17 个，上段 [300,600] 米 1 个。上段为预印本在 400 米报告的相对 PSNR 增益。另有 36 个未按单一高度归类的结果、6 个覆盖率和 2 个中断率。图 7(d) 的 [16 个校准均差](resources/calibration.csv)单独登记。

[按评估协议关联材料](resources/height_results.csv)后，56 个逐高度估计值中，49 个只关联许可未明的材料，4 个未匹配到材料，3 个只关联受限数据。两项使用 SpectrumNet 的研究贡献了 39 个值。表 X 按空间任务对论文分组：以接收高度变化为主的 48 篇中，15 篇可关联到 24 项不同材料，7 篇至少关联一项明确开放的材料。

## 从哪看起

- [按接收高度与验证任务浏览](resources/height_tests.md) · [逐篇用途和边界](resources/receiver_height_matrix.csv) · [68 条作者稿比对](resources/version_matches.csv)
- [文献数值核算](scripts/compare_reported.py) · [三幅图的计算说明](tutorials/reproducibility_protocol.md) · [本地复算代码](scripts/check_examples.py)
- [182 篇论文及预印本](resources/papers.md) · [筛选记录](resources/screening.csv) · [原始 210 条编码](resources/core_coding_matrix.csv)
- [数据集](resources/datasets.md) · [代码](resources/code.md) · [模型与权重](resources/models.md) · [本地演示](resources/demos.md) · [评估步骤](resources/protocols.md)
- [32 个基准族](resources/cards/README.md) · [22 组实验协议](resources/benchmark_result_card_ledger.md) · [100 个摘录值](resources/reported_values.csv) · [作者版定位](resources/source_versions.csv)
- [低空采样](resources/low_altitude_3d_coverage.md) · [教学算例的来源与校验值](resources/teaching_inputs.csv) · [字段说明](resources/artifact_index.md)

例如，SpectrumNet 的一项对照在每个目标平面抽取 50 个点，RadioLAM 在三个平面合计抽取 50 个点。两者的预算不同。比较时还须分清目标街区缺少整层和训练阶段从未出现该高度。可从 [RadioLAM 卡片](resources/cards/radiolam.md) 开始。

## 2026 年 12 月 28 日的三个分母

单位 | 记录结果 | 解释边界
---|---|---
论文 | 原 210 条保留 110 条，另补 72 条。182 篇中 52 篇匹配到材料，50 篇有公开入口，44 篇有直接发布关联（其中 42 篇有直接公开入口），23 篇关联至少一项明确开放的材料。 | 其余 130 篇为待核实。DOI 可解析不等于全文开放。
独立材料 | 59 个入口对应 113 条记录：数据 39、代码 33、模型 12、演示 6、评估流程 23。其中明确开放 41、受限 12、许可未明 60。 | 可浏览不能替代再分发许可。六项演示均为本地运行入口。
基准族 | 32 组中 17 组列出数据、代码和评估流程，6 组还列出模型。前三类各有一项开放授权的有 5 组，四类均满足的有 2 组。 | 同一基准族中的文件未必适合复现同一结果。

核对 [143 条关联](resources/relationships.csv)、[独立材料台账](resources/artifact_availability_ledger.csv)、[论文对照表](resources/publication_artifact_alignment.csv)、[复核记录](resources/reproducibility_scorecard.csv) 与 [基准表](resources/benchmark_families.csv)。另有[五个辅助链接](resources/context_only.csv)，供查阅，不计入分母。

[状态说明](resources/open_artifact_taxonomy.md) 区分机器访问、助手检查与人工复核。人工日期留空表示待核实。查看[冻结记录](resources/entry_checks.csv)和[近期链接报告](resources/link_check_latest.md)。没有条目被标为成功复现原论文模型分数。

[许可](LICENSE)只覆盖本仓库原创说明和索引元数据。第三方内容按原始发布方条款处理。仓库不收录论文 PDF、原始测量、数据镜像、模型权重或第三方源码。引用时请说明原文与版本。[发布检查](PUBLISHING.md) · [反馈更正](CONTRIBUTING.md)。此前的广义资源版本可通过 Git 提交 `f77311a` 查阅。
