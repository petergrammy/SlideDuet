# SlideDuet

**给 Codex 看两张旧课件，能让新做的演示文稿更好用吗？** 我们在同一批任务上比较六条制作路线，再比较给两页、一整份和两整份历史参考稿的效果。

[先看组员更新说明](assignments/UPDATE_v2.md) · [研究方案](docs/research_plan.md) · [英文首页](README.md) · [操作卡](assignments/05_experiment_protocol.md)

**[公开版汇报（PDF）](reports/SlideDuet.pdf) · [评分与耗时分析](reports/analysis54.md) · [真人盲评与“AI 味”评分](reports/human_evaluation.md)**

[54 份首稿及复核记录](results/README.md) · [逐题配对数据](analysis/paired.csv) · [问卷匿名汇总](results/human/)

54 份首稿全部可用。三种入围工具共同完成的 12 个条件中，HTML 与 PowerPoint COM 的 AI 清单均分同为 87.50，HTML 每份平均快 2 分 08 秒。

给出示范集 A 中的两页课件后，9 组同工具同题比较有 1 组提分、6 组持平、2 组降分，平均多用 2 分 49 秒。A 集三档合计 27 次比较中，26 次耗时增加。每个条件仅运行一次。

离线盲评收回 20 份答卷，共 51 对稿件、102 票。Keynote 分别参考 A、B 两套课件中的两页时，三道题的清单分逐题相同。各自与同一组无示范稿比较，A 组稿件的偏好份额为 16.7%，B 组为 66.7%。每组仅 6 票，“相当”计半票。

线上补充问卷另收回 8 份答卷，含 41 次比较。评审分别给两版打分，共得到 82 次主观“AI 味”评分。

本次未实测配对返工时间，无法估计节省了多少人工。

## 课程实验 v2

统一选择 **Codex 6.3 Astra，推理档位 High**。一次一题、一条路线、一个全新会话。所有条件从零生成整稿。英文 16:9，学术 16 页，经济 15 页，教育 21 页，单次 15 分钟。

| 阶段 | 做什么 | 完成次数 |
|---|---|---:|
| P0 | 六路 × 三题，无额外示范 | 18 |
| A 主实验 | 三条入围路线 × 三题 × P2、P4、P5 | 27 |
| B 稳健性检验 | T4 × 三题 × P2、P4、P5，换另一套课件 | 9 |

两套示范复用同一批 P0。独立题目只有三道。T4 保留一席，筛选后另有 T5、T3 入围。详见[资格调整与筛选记录](results/README.md)和[复算方法](analysis/README.md)。

在仓库根目录运行 `python scripts/check_human.py` 可核对匿名汇总。

## 课程分工与任务书

| 角色 | 任务书 | 先做什么 |
|---|---|---|
| 组长 | [四条 Mac 路线](assignments/01_leader.md) | 对齐环境，分发 P0，负责 12 次 |
| 组员 A | [真人盲评](assignments/02_human_evaluation.md) | 用自造图试填，组织约 20 位评审 |
| 组员 B | [PowerPoint COM](assignments/03_powerpoint_com.md) | 验证桌面 PowerPoint，做 3 次 |
| 组员 C | [python-pptx](assignments/04_python_pptx.md) | 验证生成与渲染，做 3 次 |

组员代号与示范集代号分别使用。教学 AI 可以读任务书。正式生成会话只看本题材料、[当次提示](prompts/README.md)和获派的[示范](demonstrations/README.md)。不要把评分资料或整包交给生成 Agent。

[数据下载](data/README.md) · [盲评](human_eval/README.md) · [计分](evaluation/README.md) · [分析](analysis/README.md) · [课程提交](assignments/06_submission_checklist.md) · [第三方材料](THIRD_PARTY.md)
