# SlideDuet

**给 Codex 看两张旧课件，能让新做的演示文稿更好用吗？** 我们在同一批任务上比较六条制作路线，再比较给两页、一整份和两整份历史参考稿的效果。

[先看组员更新说明](assignments/UPDATE_v2.md) · [研究方案](docs/research_plan.md) · [英文首页](README.md) · [操作卡](assignments/05_experiment_protocol.md)

**2026 年 12 月 26 日 · [首轮成绩、评分复核与晋级记录](results/README.md)**

18 份无示范基线稿已完成，按 AI 复核的清单得分筛选出 T4、T5、T3。第二阶段 36 次已排程，示范效果和真人偏好尚未测量。

## 课程实验 v2

统一选择 **Codex 6.3 Astra，推理档位 High**。一次一题、一条路线、一个全新会话。所有条件从零生成整稿。英文 16:9，学术 16 页，经济 15 页，教育 21 页，单次 15 分钟。

| 阶段 | 做什么 | 计划次数 |
|---|---|---:|
| P0 | 六路 × 三题，无额外示范 | 18 |
| A 主实验 | 三条入围路线 × 三题 × P2、P4、P5 | 27 |
| B 稳健性检验 | T4 × 三题 × P2、P4、P5，换另一套课件 | 9 |

两套示范复用同一批 P0。完整计划为 54 次，独立题目只有三道。若 T4 不合格，不替换检验路线。具体见[排程和筛选](experiments/README.md)。

## 我该看哪一份？

| 角色 | 任务书 | 先做什么 |
|---|---|---|
| 组长 | [四条 Mac 路线](assignments/01_leader.md) | 对齐环境，分发 P0，负责 12 次 |
| 组员 A | [真人盲评](assignments/02_human_evaluation.md) | 用自造图试填，组织约 20 位评审 |
| 组员 B | [PowerPoint COM](assignments/03_powerpoint_com.md) | 验证桌面 PowerPoint，做 3 次 |
| 组员 C | [python-pptx](assignments/04_python_pptx.md) | 验证生成与渲染，做 3 次 |

组员代号与示范集代号分别使用。教学 AI 可以读任务书。正式生成会话只看本题材料、[当次提示](prompts/README.md)和获派的[示范](demonstrations/README.md)。不要把评分资料或整包交给生成 Agent。

[数据下载](data/README.md) · [盲评](human_eval/README.md) · [计分](evaluation/README.md) · [分析](analysis/README.md) · [课程提交](assignments/06_submission_checklist.md) · [第三方材料](THIRD_PARTY.md)
