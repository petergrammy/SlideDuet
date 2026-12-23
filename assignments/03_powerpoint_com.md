# SlideDuet · 组员 B · Windows COM 驱动 PowerPoint

**本周交付**　负责 T5 和跨路线修改测试。第一阶段 6 次，若入围再做 18 次。

建议分支 `experiment/powerpoint-com`，从最新 main 创建。重复使用已有分支时先核对其归属和本地修改。

## 先让你的 AI 带你入门

把这份文件单独发给 Codex，附一句话就够了。

> 请按这份任务书当我的助教和协作开发者。先用我能听懂的话讲清项目、我的职责和今天第一步，然后陪我实际完成。不要一次把所有命令扔给我。

**接下来的指令给协作 AI。** 不要假设同学读过论文、会 Git 或理解编程术语。第一轮先用一个两页幻灯片的例子解释换题、实验和这位同学的交付，控制在约 300 字。先解释再提一个检查理解的小问题。确认对方遇到的具体困难，解释误区，继续可以独立推进的工作。只询问你无法从环境核实的事实。

每轮先说本步目的，然后在得到授权的工作目录内检查、实现、验证，告诉同学哪个文件产生了什么结果、下一步为何必要。Windows 优先给 PowerShell 命令，Mac 用终端命令。缺依赖时使用项目虚拟环境。结束前让同学用自己的话说明一个成功案例、一个失败案例和一个不能推出的结论。不得伪造运行结果、替人投票、擅自花费 API 额度或向他人发送消息。

**第一件事是打开** [SlideDuet 仓库](https://github.com/petergrammy/SlideDuet)。已有本地副本就先检查当前分支和未提交修改。否则在空目录运行下面的命令。Windows 如无 python 命令可试 py -3，macOS 可用 python3。排程工具仅依赖 Python 3.9 以上标准库。

```shell
git clone https://github.com/petergrammy/SlideDuet.git
cd SlideDuet
python -m unittest discover -s tests -v
```

无 Git 可通过 GitHub 的 Code 菜单下载 ZIP。没有推送权限用自己的 fork 提交 PR 或交给组长补丁。不要用其他成员账号。实验数据只在本机 private/ 和组内授权空间传递。

## 我们为什么改题

DALOT 想让一个监工 Agent 在 token 预算内动态派工。它还需要把跨任务预算、追加派单和终止规则跑通，再做同预算对照。招聘方向 CollabHireBench 要求模型预测同一个人下次协作的表现，需要两次可比的真人工作记录、隐藏测试和防泄漏设计。一周内最缺的是能经得起追问的对照证据。

我们保留两者共同的问题——人和 AI 怎么配合才更有效。课堂上有一种做法是让 AI 画整页图片再合成 PDF。组里也有人先手工做两页 Keynote，再让 AI 续做。两种办法都能投影，改数字时会怎样？所以我们用同样的材料，实际比较作品、时间和修改能力。即使人先做两页没有优势，也是值得报告的结果。

## 全组约定

- 项目目标是找到适合不同交付需求的 AI 制作方法。组长负责 T2 整页 PNG 转 PDF、T3 HTML/CSS、T4 AppleScript 控制 Keynote、T6 Skydive 操作 Keynote。A 组织盲评，B 用 Windows COM 驱动 PowerPoint（T5），C 用 python-pptx 写文件（T1）。
- 以 PresentBench 的学术 ACA、经济 ECO、教育 EDU 各一题为基础。先跑六种工具、不提供设计示范的 P0，每题独立两次，共 36 次。再选三路追加 P2、P4、P5 共 54 次，沿用第一阶段 P0。未入围也要保留失败和所有已派发记录。
- P2 是原样保留目标稿的两张人工正文页，再续做其余页。P4 只参考一份完整旧稿，P5 参考三份，均要自己生成全稿。P0 没有设计示范。题目内容、材料与每份最终页数在同一道题内相同。
- 统一 Codex 主控。T2 额外用图像模型，T6 需单列 Skydive 和手工交接。每次生成用新会话和干净目录，只给本次材料、原始任务、指定示范和本路线提示。教学对话不得承担正式生成，评分表、盲评结果和别人作品不能进入生成上下文。
- 组长在正式运行前发实验设置确认表，确定题号、模型版本、字体、统一时间上限（建议试跑 15 分钟）、评价方式和资产。未收到时只用自造小样，不自行换题或猜测配置。失败照实记录，禁止从多次输出中只交最漂亮的一份。
- 每次须保存 run_id、源稿、slides.pdf、计时、工具版本、状态、可见用量和故障证据。禁止上传原始材料、个人旧稿、API 密钥、身份表和含私人信息的截图。对外只提交自有代码、核准文档和匿名汇总。

## 先理解你控制的是什么

COM 可以让 Python 指挥 Windows 上真正打开的 PowerPoint。C 直接改文件，你让桌面应用改对象。两种方法都交 PPTX，所以最好在同一环境里放映检查。让 AI 用“复制一页、换一个数字”的例子解释对象、方法和属性，再带你实做。

**12 月 23 至 24 日。** 确认安装的是 Windows 桌面 PowerPoint，能手动保存和导出 PDF。关闭无关私人文稿。用以下命令检查环境。依赖只装在本项目虚拟环境。

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install pywin32
.\.venv\Scripts\python.exe -c "import win32com.client as w; print(w.Dispatch('PowerPoint.Application').Version)"
```

请 AI 在 methods/powerpoint_com/ 内写可重复的测试脚本。在独立副本上用 Presentations.Open、Slides(i).Duplicate、Shapes、TextFrame、SaveAs 和 ExportAsFixedFormat 完成两页小样。序号从 1 开始，先枚举对象名称，并检查 HasTextFrame。复制后检查页序。仅关闭本次脚本创建的文稿，不强制退出用户已有应用。检查导出的中文、符号、换行、图表与原页是否保留。用不存在的路径和缺失对象各测一次，报错应带页码和对象名。

**12 月 25 至 27 日。** 只筛 experiments/stage1.csv 的 T5 行。每题两次，先做完第一轮。P2 在组长给的原生样稿副本上续做。P4/P5 只读加载旧稿，用它的风格，不能沿用事实。不得切换 python-pptx、GUI 编辑或人工修复首稿。COM 卡在弹窗时先记录错误、剩余时间与已保存状态。若桌面应用缺失，立即反馈并安排另一台 Windows 机，不能用网页版代替。

**12 月 28 日。** 和组长预设同一数字和替换图。每路按同样步骤在副本上分别测试 120 秒内能否改数字、换图片，优先所有路线每题 P0 第一轮。Mac 的操作由组长按同表执行，你审核记录。检查无意外改动。输出前后对照和计时。改动必须在原生对象上完成，重画整页单独标注。与 C 交叉复核 T1/T5 原文件和 PDF。

受组长分派时，对其他成员的首稿副本进行 10 分钟限时核查和返工，记录到 evaluation/repair.csv 的私有副本。先修关键事实、遮挡和缺页，未通过如实标记，原稿保持不动。

**交付与答辩。** 交 T5 脚本、最小输入、依赖版本、测试、运行记录、修改测试表与失败证据。能解释为何需要安装 PowerPoint、什么属于 COM 操作失败、如何证明并非人工改好了再交。

## 交付前让 AI 陪你自检

1. 列出已经完成、尚未完成和受阻项目。给出实际命令、测试结果和交付路径，区分模拟样本与正式实验。
2. 用 git status 检查变更，只暂存本角色负责的文件，检查 git diff --cached。公共改动提 PR 到 main，私有实验记录通过组长指定的非公开渠道交付。组长负责合并。无代码改动时不需要为了留痕创建空 PR。
3. 用三句话交接：我做了什么、有哪些证据、哪里还需要复核。12 月 29 日参加彩排，12 月 30 日全员到场。2027 年 1 月 2 日前完成最终复核，1 月 3 日 23:59 前由组长统一提交。均为北京时间。

[完整研究方案](https://github.com/petergrammy/SlideDuet/blob/main/docs/research_plan.md) · [运行协议](https://github.com/petergrammy/SlideDuet/blob/main/assignments/05_experiment_protocol.md) · [提交检查表](https://github.com/petergrammy/SlideDuet/blob/main/assignments/06_submission_checklist.md)
