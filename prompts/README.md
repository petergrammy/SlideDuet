# 正式生成指令

先在 Codex 界面选 **6.3 Astra / High**，在 [运行记录](../configs/run.example.json) 填入实际值。指令不负责设置模型。用教学会话或本地终端在仓库根目录运行以下命令，正式会话只接收对应的英文输出。示例编号不代表已经入围。

```shell
python scripts/prompt.py ECO-R1-T5-P0
python scripts/prompt.py ECO-R1-T4-P2-A
python scripts/prompt.py ECO-R1-T4-P2-B
```

[模板](templates.json) 根据题目指定页数、根据工具限制制作方式、根据策略和材料后缀指定 PNG 数量。P0 与组内首发包的 18 份文本相同。脚本只核查编号结构及允许的组合，实际执行必须在组长发放的排程中。不要自行加提示、把模板全文粘进去或让正式会话访问仓库。

只放本题 material.pdf、instructions.md，示范条件再加解压好的 examples/。工具自身的必要权限弹窗按预案处理，生成中不提供人工设计建议。详见 [操作卡](../assignments/05_experiment_protocol.md)。
