# 真人盲评与补充问卷

[真人评价报告](../reports/human_evaluation.md) · [匿名汇总](../results/human/) · [复算说明](../analysis/README.md)

离线盲评收到 20 份答卷、102 票。其中 91 票选定一版，10 票选“相当”，1 票选“无法判断”。线上补充问卷收到 8 份答卷，含 41 次比较和 82 次主观“AI 味”评分。两批结果分开统计。

在仓库根目录运行 `python scripts/check_human.py` 可核对公开汇总，无需任何原始问卷。以下为原定的离线问卷发放与计票流程。

## 组员 A 的盲评手册

完整计划共 15 对 P0 工具比较、27 对 A 主实验、9 对 B 稳健性检验。两套示范都参照相同工具的同题 P0。每对分给两位不同的评审，左右位置互换，共 102 个位置，20 人各看 5 或 6 对。缺稿按实际缩减。

先读 [任务书](../assignments/02_human_evaluation.md)。本目录描述发放和回收规范，问卷由 A 在小样试填通过后部署。脚本可以离线生成清单和计票，无需运行网站。

1. 组长交齐两张完成表，A 与组长核对入围列表。按[方案第 3 节](../docs/research_plan.md)从每个未返工首稿导出三张事先指定的正文内容，保持同题等尺寸、同屏顺序和可读分辨率。用随机码代替文件名，去除作者和软件信息，检查图片也没有暴露条件。
2. 在仓库根目录运行下列命令。用仅本地留存的随机整数替换 SEED，占位词不能直接运行。--eligible 与晋级时保持一致。输出到空目录。

```shell
python scripts/study.py ballots private/vote --stage1 private/s1/stage1.csv --stage2 private/s2/stage2.csv --eligible T1 T2 T3 T4 T5 T6 --seed SEED
```

3. PRIVATE_key.csv 中 reference 对应 ref_code，variant 对应 alt_code。按映射给匿名图片命名。skipped.csv 是缺稿配对，不用别的稿替换。ballots.csv 按 rater 分成独立问卷，每人只看分配给自己的左右样本和题干。不能发整张表或映射。20 个名额为 V01 至 V20。若缺人保留未交行，不让同一人代投两次。
4. 先说明自愿、可退出、用于匿名课程统计。建议先给定受众和任务场景，再问“假设明天由你向指定听众讲解这份材料。只看这三页，哪一版更容易读懂、重点更清楚，也更适合直接放映？”选项 L 左、R 右、T 相当、U 无法判断。只改 vote 列，未回收留空。重复提交只用事前约定的首份完整答卷，留清洗日志。
5. 保存为 UTF-8 CSV，在私有目录统计。检查未知码、重复、换边和空票。两份原始分配行均保留。问卷分享链接不能暴露其他人的记录。

```shell
python scripts/tally.py private/vote/ballots.csv private/vote/PRIVATE_key.csv private/vote/pair_scores.csv
```

preference 指 variant 的份额，按 (胜 + 平/2) 除以有效票。第一阶段对照为 T4，第二阶段为本工具 P0。两票都无法判断则留空。输出是一对一行，仍含方法映射，审查后仅发布按条件聚合的统计。不能据此给未比较的条件做全排名。
