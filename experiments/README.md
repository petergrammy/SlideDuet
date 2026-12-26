# 排程与入围 · v2

Python 3.11，在仓库根目录运行。所有输出用新目录，脚本不会覆盖旧结果。已收到首发包可直接采用其中的分工表，顺序与 [stage1.csv](stage1.csv) 一致。组长汇总时保留前六列，更新 status、score100 和 seconds。

```shell
python scripts/study.py plan private/s1
```

- 每题每工具派发一次，P0 共 18 行。planned 待办，ok 须有 0–100 分，failed 记 0 或空。所有已执行行填写非负实测秒数。未尝试不能填失败。评委出错保留待办并单独注明。
- 第一阶段判完后执行下方命令。示例假定六路皆具备示范资格，实际按事前自检保留 `--eligible` 后的合格编号。脚本再剔除零成功路线。T4 合格时保留一席，余位依次按可用数、含失败均分、耗时中位数和编号决定。无合格路线则停止。

```shell
python scripts/study.py advance private/s2 --stage1 private/s1/stage1.csv --eligible T1 T2 T3 T4 T5 T6
```

`private/s2/stage2.csv` 含每个入围者 9 行 A，T4 入围时另加 9 行 B。示例 `ECO-R1-T4-P2-A` 与 `ECO-R1-T4-P2-B` 共用 `ECO-R1-T4-P0`。按 owner 筛行，保留排程顺序和完整后缀。首轮随机种子 20261223，后续合并洗牌种子加一。不得另选表现更好的一次。

两表全部核实后按 [盲评手册](../human_eval/README.md) 开票。示范包和记录表不随代码分发。
