# 从论文找材料，再对照实验

1. 在[论文目录](../resources/papers.md)找到论文键。用[关联表](../resources/relationships.csv)确认材料是原作者发布、基准组织者提供，还是该研究复用的输入。
2. 进入[基准族卡片](../resources/cards/README.md)，查看各条 JSON 的原始入口、版本、许可证与可核实范围。人工日期为空表示尚未由人工复核。
3. 在[对照协议](../resources/benchmark_performance_disclosure.csv)和[取数表](../resources/reported_values.csv)按原文表号与任务取值。同一方法在不同单位、测试区域、采样预算下的数字不能组成排行榜。

以 [RadioLAM](../resources/cards/radiolam.md) 为例，三层共 50 个读数对应的名义密度约为 0.102%，SpectrumNet 每层 50 个读数约为 0.305%。两者都先用全部格点作为分母。若需知道各层实际可选概率，还要核查建筑掩码。

在[高度清单](../resources/receiver_bands.md)中选择 Lake。先查看 XL-I 的第一次航测，再将 XL-R 的两项预测在同一轮新航测上比较。6.38 − 5.22 = 1.16 dB，表示参数更新前后预测误差的差值。另一次航测的 4.74 dB 不属于这对比较。

再看 BDFlow 的 108 米和 150 米。前者在训练高度范围内，后者在范围外。是否真正检验外推，还要检查校准及本地输入里有没有目标高度的信号值。详见[高度协议](low_altitude_benchmark_workflow.md)。

[教学输入](../resources/teaching_inputs.csv)和[复核步骤](reproducibility_protocol.md)用于核对统计与插值，不等同于复现论文的训练结果。第三方材料请从原始入口按许可获取。

## 复算图 4、6、8、9、10

使用 Python 3.12。图 7、9、10 只需仓库自带数值和 Python 标准库。在仓库根目录运行下列第一行即可核对高度变化、两组消融差值和 100 条取数记录的协议编号。其余命令需 NumPy 2.3.5 和从上游单独取得的原始文件，路径改为实际位置。三个文件可以分开核对。

~~~sh
python scripts/compare_reported.py
python -m pip install numpy==2.3.5
python scripts/check_examples.py --deeprem /path/to/TestRSRPDataset.zip
python scripts/check_examples.py --airwise /path/to/test.npz
python scripts/check_examples.py --lacn /path/to/Before.csv
~~~

图 4 检查固定测点预算下的中央空区；图 6 检查两端有效的高度插值和缺失下端点的比例；图 11 比较全量观测与共同网格。LACN 仅限符合其条款的非商业学术分析。请在仓库外保存原始文件，切勿上传坐标、逐条记录、模型权重或原论文附件。脚本只显示汇总值。

解读图 11 时，先把 75 m 和 230 m 的采样限制在四个高度都有记录的 74 个网格，依然按测点计权。保留的 108 和 106 个测点给出 −89.500 和 −90.625 dBm。改为每格一个中位数，两组中位数之差为 −1.3125 dB（230 m 减 75 m）。如果逐格相减再取中位数，结果是 +0.0325 dB，37 格上升、36 格下降、1 格持平。将 x 方向的网格边界平移半格，两组中位数之差变为 −0.1875 dB。格内位置及服务小区仍可能不同，不能据此认定升高造成了功率变化。

同一组 74 格中，400 米和 500 米的信号功率中位数分别是 −88.13 和 −89.72 dBm，信干噪比中位数分别是 9.19 和 5.47 dB。它们是描述性汇总，不计入分高度预测误差值。图 12 中的材料统计按实验协议与材料编号关联。许可未明时，应查看原发布说明或联系作者。
