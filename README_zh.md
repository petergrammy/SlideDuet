# SlideDuet 人类究竟需要做几页 PPT

[English](README.md) · [完整研究方案](docs/research_plan.md) · [换题背景](assignments/00_project_context.md) · [提交检查](assignments/06_submission_checklist.md)

我们希望知道，做演示时该用什么工具，先手工设计两张正文能不能节省总工时。课程版固定比较两张示范页，不寻找最优示范页数。

**进度**　方案、排程、评测适配器和计票工具已建立。任务与版本待冻结，尚无正式生成结果和真人数据。

## 拿到任务后怎么开始

只下载自己这一行的 Markdown 文件，交给 Codex，说“请先讲清楚这个项目和我的职责，然后一步一步带我完成任务，最后帮我准备答辩”。这份对话用于学习和协调，正式生成另开干净会话。

| 角色 | 打开任务书 | 首项交付 |
|---|---|---|
| 组长 | [四条 Mac 路线与研究统筹](assignments/01_leader.md) | 选题冻结、示范材料、T2 T3 T4 T6 小样 |
| A | [盲评与统计](assignments/02_human_evaluation.md) | 匿名问卷、两人试填、约 20 人招募 |
| B | [Windows COM 与 PowerPoint](assignments/03_powerpoint_com.md) | 桌面对象操作、PDF 与修改测试 |
| C | [python-pptx 与评分校验](assignments/04_python_pptx.md) | 文件生成、重开检查、评分验证 |

## 实验顺序

1. [准备 PresentBench](data/README.md)，组长填写 [实验设置确认表](configs/freeze.example.json)，准备 [示范](demonstrations/README.md)。
2. 按 [实验操作卡](assignments/05_experiment_protocol.md) 和 [提示模板](prompts/README.md) 完成 [36 次基线](experiments/stage1.csv)。六条路线的操作边界见 [方法表](methods/README.md)。
3. [晋级排程](experiments/README.md) 锁定三路，新增 54 次。官方 [整稿评分](evaluation/README.md) 和 [共同页盲评](human_eval/README.md) 单列。
4. 按 [结果分析](analysis/README.md) 汇总时间和失败，准备 [答辩](reports/README.md)。代码、材料与授权边界见 [第三方说明](THIRD_PARTY.md)。

12 月 30 日汇报，介绍 7 分钟、问答 3 分钟。2027 年 1 月 3 日 23:59 前完成 Canvas 提交。均为北京时间。
