# 相关工作

面对一套旧课件，用户可以挑两页作为示范，也可以把整套课件交给生成工具。两种做法需要的准备不同，工具能从中利用的信息也可能不同。**固定题目和制作工具后，给两页示范能改善首稿吗？再增加到一份、两份完整课件，首稿得分和生成用时会怎样变化？**

## 从旧稿学习版式与表达偏好

[PPTAgent](https://aclanthology.org/2025.emnlp-main.728/) 先识别参考页的功能和内容结构，再按新稿大纲选择合适的页面进行编辑。在[表 7](https://aclanthology.org/2025.emnlp-main.728.pdf#page=7) 的消融实验中，研究者取消大纲指导，改为随机选取参考页。连贯性得分从 4.48 降至 3.36，设计得分则从 3.27 变为 3.30。同一次改动对两项指标的影响很不一样。该实验考察了如何选页，尚不能据此判断用户应提供多少页。

在个性化生成研究中，[SlideTailor](https://arxiv.org/abs/2512.20292) 从一篇论文及其配套演示稿中学习用户如何取舍和组织内容，另用视觉模板指导排版。[SPIRE](https://arxiv.org/abs/2607.00407) 关注单页设计，利用少量参考页推断用户期望的布局和视觉层次。[KeyDeck](https://arxiv.org/abs/2611.33715) 将个性化扩展到多篇论文的综合汇报。它从论文及其配套演示稿中提取叙事和内容偏好，从另一份演示稿中提取视觉与文字表达偏好。

这些研究区分了旧稿的多种用途。SlideDuet 将旧课件的用途限定为**视觉示范**，要求新稿的事实来自本题材料。用户只提供历史页面截图，无需准备与旧稿配套的原文或可编辑模板。由此可以单独追问，通用生成工具获得更多风格示例后，整份新稿的内容覆盖和忠实度是否也会变化。

## 跨制作方式的质量评价

[SlidesGen-Bench](https://aclanthology.org/2026.emnlp-main.1482/) 比较原生 PPTX 文件、HTML 代码和整页图像等不同生成方式，分别评价内容、美感和可编辑性，并用真人偏好数据检验美感指标。这个划分对实际使用很重要。一页财报即使在投影时清晰易读，也可能很难在交稿前改动其中一个数字。

[PresentBench](https://arxiv.org/abs/2603.07244) 将评价落实到具体任务和原始材料，共包含 238 个实例，平均每个实例有 54.1 个二元检查项。SlideDuet 从中选取论文、财报和教学各一题，每题预选 10 项，对完整性、正确性、忠实度、可读性和指令符合度等权计分。各轮均由 AI 评审。未通过或标疑的项目交由新的评审独立复核，两轮有分歧时再引入第三名评审，按多数票裁定。这是针对课程实验改编的清单与评审流程，分数不能和原基准榜单直接比较。

## 从单次推理延迟到整份演示稿的生成用时

Yamaguchi 等（2026）在 [Parallel In-context Learning for Large Vision Language Models](https://arxiv.org/abs/2603.16092) 中研究了多模态上下文学习的速度与准确率。[表 1](https://arxiv.org/pdf/2603.16092#page=4) 列出了 0、8、16、32 个示例下的推理用时。[图 3 与评价指标](https://arxiv.org/pdf/2603.16092#page=6) 进一步比较了 8、16、32 个示例在不同分组数量下的任务准确率与单次查询平均推理时间，考察并行处理能否降低延迟。在演示稿生成研究中，[KeyDeck 的图 9](https://arxiv.org/html/2611.33715v1) 则比较了不同系统完成整稿的运行时间和推理成本。

SlideDuet 将这两个问题联系起来。我们固定制作工具和题目，改变用户提供的历史页面数量，考察从任务开始到首稿交付的总用时。旧课件页只用作视觉参考，页数与多模态上下文学习中输入和答案组成的示例数无法直接换算。工具调用、自查和导出也会影响整稿用时，因此单次推理延迟的变化不足以预测用户要多等多久。

## 本研究的区别与贡献

**第一，将用户提供的示范量设为可直接比较的实验条件。** 六种制作方式先在无示范条件下完成相同三题。随后，入围的三条路线（HTML、AppleScript 驱动 Keynote、PowerPoint COM）各自测试三档示范，分别为两张正文页、一份完整旧稿和两份完整旧稿。各档都与同工具、同题目的无示范首稿[逐一配对](../analysis/paired.csv)。例如，入围工具的无示范均分为 87.78，六种工具的无示范均分为 83.89。选用前者作为基线，可以避免把筛选工具带来的分差计入示范收益。

**第二，把提供的页数与实际展示方式分开记录。** 在示范集 A 中，三档分别提供 2、52 和 107 页。对有独立核验记录的 HTML 和 AppleScript 两条路线，[三档中每次单页展示数的中位数均为 2 页](../results/stage2/measurements.csv)，长课件主要以缩略图拼图呈现。增加输入页数并不保证更多页面被单独展示。展示记录也无法证明模型逐页理解了内容。我们另在 AppleScript 路线上更换整套示范，检验结论对材料选择是否敏感。

**第三，结合质量变化与额外等待时间评价示范的实际收益。** 我们分别记录每份首稿的清单得分与生成用时，并在同题同工具下比较两者的变化。以两页示范为例，九组配对平均多用 169 秒，只有一组提分。另设的[真人盲评](human_evaluation.md)考察观众对指定页面的偏好。例如，Keynote 分别参考 A、B 两套课件中的两页时，三题的清单分逐题相同。各组稿件与无示范稿相比，偏好份额分别为 16.7% 和 66.7%。每组仅有 6 票，难以据此外推。生成用时也不能折算为节省的人工时间。

**第四，分开估计引入示范与追加示范的时间差。** 我们将同工具、同题目的整稿用时差拆为两段，分别比较从无示范到两页、从两页到两整份课件的变化。[A 集九组配对](analysis54.md)中，前一段占平均额外用时的 **72.04%**。各档平均用时依次上升，但只有一组的用时严格逐档增加。这项探索性发现描述的是整稿交付时间的差异。两阶段的计时和并发安排不同，尚无法确定示范处理本身的时间成本。

本研究的贡献集中在上述配对设计与实测记录。54 份首稿来自三道题，每个条件只运行一次，多个比较共用同一份基线。增加示范时，页面内容和展示方式也随之变化。因此，结果用于描述这些工作流程下的取舍，不能据此确定适用于所有任务的最佳页数。

## 参考文献

1. Zheng, H., et al. (2025). [PPTAgent: Generating and Evaluating Presentations Beyond Text-to-Slides](https://aclanthology.org/2025.emnlp-main.728/). EMNLP, 14402–14418. [表 7](https://aclanthology.org/2025.emnlp-main.728.pdf#page=7).
2. Zeng, W., Ouyang, M., Cui, L., & Ng, H. T. (2026). [SlideTailor: Personalized Presentation Slide Generation for Scientific Papers](https://arxiv.org/abs/2512.20292). AAAI.
3. Liu, T., et al. (2026). [Personalization as Inverse Planning: Learning Latent Design Intents for Agentic Slide Generation via Structural Denoising](https://arxiv.org/abs/2607.00407). [ECCV, Part LVII, 363–380](https://dblp.dagstuhl.de/db/conf/eccv/eccv2026-57.html).
4. Ozden, T. C., et al. (2026). [KeyDeck: Multi-Paper-to-Slide Generation via Cross-Paper Synthesis and Reference-Guided Personalization](https://arxiv.org/abs/2611.33715). arXiv:2611.33715.
5. Yang, Y., et al. (2026). [SlidesGen-Bench: Evaluating Slides Generation via Computational and Quantitative Metrics](https://aclanthology.org/2026.emnlp-main.1482/). EMNLP, 33865–33907.
6. Chen, X.-S., et al. (2026). [PresentBench: A Fine-Grained Rubric-Based Benchmark for Slide Generation](https://arxiv.org/abs/2603.07244). arXiv:2603.07244.

7. Yamaguchi, S., Chijiwa, D., Sakao, T., & Hasegawa, T. (2026). [Parallel In-context Learning for Large Vision Language Models](https://arxiv.org/abs/2603.16092). CVPR 2026 Findings.

本研究的设计与数据见[研究方案](../docs/research_plan.md)、[实验记录](../results/README.md)及[54 份首稿分析](analysis54.md)。
