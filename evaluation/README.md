# 三题子集的整稿评测

固定版本的 [judge_all.py](https://github.com/PresentBench/PresentBench/blob/e70ff01da962274e1e3cc03f77ec435ad66c5eb6/judge_all.py) 会先检查 238 题总数。--limit 是分层抽取，不能保证正好选到我们指定的三个题。本项目调用它的 run_once 单题函数。生成端的 6.3 Astra / High 设置与评委配置分别记录。保留原版评分，不把未运行的其余任务填成零。

为每个 RUN_ID 建独立评测根目录。把未返工整稿放在 private/judge/RUN_ID/CASE_PATH/generation_task/results/slides.pdf。替换命令中的占位符，CASE_PATH 是数据集内的实际相对路径。先运行本地存在性检查。它不会验证 PDF 的画质和内容。

```shell
python scripts/presentbench_case.py --data private/presentbench-three/pb --case "CASE_PATH" --out private/judge/RUN_ID
```

需要统一的授权、预算、数据处理许可、独立评委环境与模型设置才执行下一条。它会将材料与稿件发送至外部评委并可能计费。按上游说明在评委进程配置环境变量，不把密钥写入仓库。当前适配器选用上游 gemini 接口。只在一份非正式样例验证评分日志与返回文件后再批量运行。

```shell
python scripts/presentbench_case.py --data private/presentbench-three/pb --case "CASE_PATH" --out private/judge/RUN_ID --upstream private/PresentBench --model JUDGE_MODEL --evaluate
```

核对输出的 score.yaml 类文件、评委版本、时间、逐项证据与适用分母。将核实过的百分制总分登记为 score100。保留日志，评委故障不得改判为生成失败。同一首稿的多次评分只属于一次生成。不要把旧评分缓存当成本次输出。

若不具备 API 条件，提前统一切为方案第 6 节的人工清单。逐项以 evaluation/items.csv 为模板，先冻结适用项，再独立复核争议。所有组同题共用相同分母和评委模式。明确写“基于 PresentBench 的人工子集评测”。图像、网页及 KEY 全稿一律统一导出 PDF 评委版。源稿可编辑性、共同页盲评和用户成本另外分析。

[人工计时表](repair.csv) 以分钟记示范准备、核查和返工，以秒记对象修改。10 分钟上限覆盖核查加修复，单项修改另限 120 秒。未打开的文稿标失败，不捏造修复用时。

## 评分前先校对

三题专用清单分别有 ACA 51、ECO 54、EDU 52 项，另有通用和逐页检查。固定原始清单版本，额外复核记录单列。不能直接用这三个数量当作所有维度的分母。

ECO 核对每股收益的起止值和增长率是否一致。EDU 核对整数示例的位宽和溢出边界。遇到清单与来源冲突，保留原项、原始评分和页码，另记复核意见。人工子集在接触成稿前锁定适用项，不能按生成结果删题。
