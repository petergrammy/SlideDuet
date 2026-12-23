# 排程与交接

在仓库根目录执行。Python 3.9+，不联网，不会启动平台、模型或评委。输出文件已存在时会停止，避免误覆盖。换一个新目录再生成。

```shell
python scripts/study.py plan private/s1
python -m unittest discover -s tests -v
```

[stage1.csv](stage1.csv) 是同一份空计划。复制到私有工作区后，各人只填写自己的 status、score100 和 seconds。status 只能从 planned 改为 ok 或 failed。可用稿填 0 至 100 的真实整稿分。失败写 0，seconds 填非负实际秒数。未测留空。唯一键 run_id，不修改表头和分配列。合并前先核对没有重复或漏行。

第一阶段六路各 6 行。根据事前可支持全部示范的名单传入 --eligible。下面假定六路都具备资格。晋级规则固定 T4 可用时保留，其余按成功数、失败记零的整稿均分、全部记录耗时中位数、编号排序补到三路。

```shell
python scripts/study.py advance private/s2 --stage1 private/s1/stage1.csv --eligible T1 T2 T3 T4 T5 T6
```

完成后 A 按 [盲评说明](../human_eval/README.md) 制作配对。若全组正式缩到一轮，所有命令统一加 --rounds 1，只使用预先划定的第一轮。写入新的目录，记录版本差异。只筛选成功稿会导致脚本拒绝。研究日志逐次写入 [记录模板](../configs/run.example.json)，报告费用和 token 时标明缺失数。
