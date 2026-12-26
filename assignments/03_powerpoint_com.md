# SlideDuet · 组员 B · Windows COM 驱动 PowerPoint

**v2 · 本周交付**　负责 T5 和跨路线修改测试。第一阶段 3 次，若入围再做 9 次。

建议分支 `experiment/powerpoint-com`，从最新 main 创建。重复使用已有分支时先核对其归属和本地修改。

[本次变更与分发指南](https://github.com/petergrammy/SlideDuet/blob/main/assignments/UPDATE_v2.md) · 旧版实验记录单独保留。

## 先让你的 AI 带你入门

把这份文件单独发给 Codex，附一句话就够了。

> 请按这份任务书当我的助教和协作开发者。先用我能听懂的话讲清项目、我的职责和今天第一步，然后陪我实际完成。不要一次把所有命令扔给我。

**接下来的指令给协作 AI。** 不要假设同学读过论文、会 Git 或理解编程术语。第一轮先用一个两页幻灯片的例子解释换题、实验和这位同学的交付，控制在约 300 字。先解释再提一个检查理解的小问题。确认对方遇到的具体困难，解释误区，继续可以独立推进的工作。只询问你无法从环境核实的事实。

每轮先说本步目的，然后在得到授权的工作目录内检查、实现、验证，告诉同学哪个文件产生了什么结果、下一步为何必要。Windows 优先给 PowerShell 命令，Mac 用终端命令。缺依赖时使用项目虚拟环境。结束前让同学用自己的话说明一个成功案例、一个失败案例和一个不能推出的结论。不得伪造运行结果、替人投票、擅自花费 API 额度或向他人发送消息。

**第一件事是打开** [SlideDuet 仓库](https://github.com/petergrammy/SlideDuet)。已有本地副本就先检查当前分支和未提交修改。若在干净的 main 上，用 git pull --ff-only 同步。若有本地改动或分叉，保留现场并在新目录取最新版。否则在空目录运行下面的命令。Windows 如无 python 命令可试 py -3，macOS 可用 python3。排程工具仅依赖 Python 3.9 以上标准库。

```shell
git clone https://github.com/petergrammy/SlideDuet.git
cd SlideDuet
python -m unittest discover -s tests -v
```

无 Git 可通过 GitHub 的 Code 菜单下载 ZIP。没有推送权限用自己的 fork 提交 PR 或交给组长补丁。不要用其他成员账号。实验数据只在本机 private/ 和组内授权空间传递。

## 我们为什么改题

DALOT 想让一个监工 Agent 在 token 预算内动态派工。它还需要把跨任务预算、追加派单和终止规则跑通，再做同预算对照。招聘方向 CollabHireBench 要求模型预测同一个人下次协作的表现，需要两次可比的真人工作记录、隐藏测试和防泄漏设计。一周内最缺的是能经得起追问的对照证据。

三个选题都在问人和 AI 怎样合作才有效。课堂上的整页出图和日常的手工排版，恰好能放在同一道题上比较。我们可以看到稿子、核对数字、计时改图，再用真实偏好检验结论。哪怕不给示范更快，也值得报告。

## 全组约定 · v2

- 选择 **Codex 6.3 Astra / High**。先核对界面并记录实际值，缺选项或意外降档立即告诉组长，不自行替换。禁止把教学会话用作实验会话。
- 每次全新工作目录与全新会话，限时 15 分钟，英文 16:9。ACA 论文 16 页，ECO 财报 15 页，EDU 教学 21 页。每个条件一次。首阶段 P0 18 次，合格路线主实验 27 次，T4 稳健性检验 9 次，合计最多 54 次。
- P0 无额外示范。P2 只看两张历史正文 PNG，P4 看完整一份旧稿的可见页，P5 看同一作者的两份。所有条件都生成完整新稿，不能插入旧课件。不要复制旧事实、署名、校徽或联系方式。
- 示范集 A 为主实验，2 / 52 / 107 张。示范集 B 为稳健性检验，2 / 49 / 165 张。组员 A、B 的字母与示范集无关。两组共享 P0。若不能读取全部图片，报告提供数、实际读取数和截断原因，不能把目录文件数当作读取数。
- 操作人只复制本题 material.pdf 与 instructions.md，示范条件再加一个 examples/。每次只粘贴该编号的英文提示。不要暴露研究假设、评分材料、仓库、其他输出或教学对话。
- 组长负责 T2 整页生图、T3 网页、T4 AppleScript、T6 Skydive。A 负责匿名问卷，B 跑 T5，C 跑 T1。记录实际工具和辅助模型。所有原始数据私交，只公开自有代码及获准的匿名汇总。

## 先理解你控制的是什么

COM 可以让 Python 指挥 Windows 上真正打开的 PowerPoint。C 直接改文件，你让桌面应用改对象。两种方法都交 PPTX，所以最好在同一环境里放映检查。让 AI 用“复制一页、换一个数字”的例子解释对象、方法和属性，再带你实做。

**12 月 26 日。** 确认安装的是 Windows 桌面 PowerPoint，能手动保存和导出 PDF。关闭无关私人文稿。用以下命令检查环境。依赖只装在本项目虚拟环境。

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install pywin32
.\.venv\Scripts\python.exe -c "import win32com.client as w; print(w.Dispatch('PowerPoint.Application').Version)"
```

请 AI 在 methods/powerpoint_com/ 内写可重复的测试脚本。在独立副本上用 Presentations.Open、Slides(i).Duplicate、Shapes、TextFrame、SaveAs 和 ExportAsFixedFormat 完成两页小样。序号从 1 开始，先枚举对象名称，并检查 HasTextFrame。复制后检查页序。仅关闭本次脚本创建的文稿，不强制退出用户已有应用。检查导出的中文、符号、换行、图表与原页是否保留。用不存在的路径和缺失对象各测一次，报错应带页码和对象名。

**12 月 26 至 27 日。** 按私发 SlideDuet_P0.zip 的 schedule/B.csv 做三次 T5。以 ECO-R1-T5-P0 为例，独立目录仅放 input/ECO 的两个文件，新会话粘贴同名 prompts 文本，交 15 页英文稿。只能用 COM 创建和编辑原生对象。遇到弹窗记录计时和错误。不能用网页版、界面操作或 python-pptx 补做。

若入围，组长派发 9 条后缀为 -A 的编号。每题各做 P2、P4、P5 一次。分别解压 A_P2_Half、A_P4_One、A_P5_Few 的 examples/ 到当次目录，按 scripts/prompt.py 输出执行。三种策略都重新生成全部页面，禁止直接导入参考页。你无需执行 -B 编号。

**12 月 28 日。** 用第一阶段前与组长预设的数字和替换图。每路按同样步骤在副本上分别测试 120 秒内能否改数字、换图片，优先所有路线每题 P0 第一轮。Mac 的操作由组长按同表执行，你审核记录。检查无意外改动。输出前后对照和计时。改动必须在原生对象上完成，重画整页单独标注。与 C 交叉复核 T1/T5 原文件和 PDF。

受组长分派时，对其他成员的首稿副本进行 10 分钟限时核查和返工，记录到 evaluation/repair.csv 的私有副本。先修关键事实、遮挡和缺页，未通过如实标记，原稿保持不动。

**交付与答辩。** 交 T5 脚本、最小输入、依赖版本、测试、运行记录、修改测试表与失败证据。能解释为何需要安装 PowerPoint、什么属于 COM 操作失败、如何证明并非人工改好了再交。

**逐次私交。** 按 run_id 归档原生源文件、slides.pdf、新版 configs/run.example.json 填成的 run.json、运行脚本及失败截图。回填 CSV 的 status 和 seconds，评分端统一填 score100。先锁定首稿，再在副本上返工。

## 交付前让 AI 陪你自检

1. 列出已经完成、尚未完成和受阻项目。给出实际命令、测试结果和交付路径，区分模拟样本与正式实验。
2. 用 git status 检查变更，只暂存本角色负责的文件，检查 git diff --cached。公共改动提 PR 到 main，私有实验记录通过组长指定的非公开渠道交付。组长负责合并。无代码改动时不需要为了留痕创建空 PR。
3. 用三句话分别说清做了什么、有哪些证据、哪里还需要复核。12 月 29 日参加彩排，12 月 30 日全员到场。2027 年 1 月 2 日前完成最终复核，1 月 3 日 23:59 前由组长统一提交。均为北京时间。

[完整研究方案](https://github.com/petergrammy/SlideDuet/blob/main/docs/research_plan.md) · [运行协议](https://github.com/petergrammy/SlideDuet/blob/main/assignments/05_experiment_protocol.md) · [提交检查表](https://github.com/petergrammy/SlideDuet/blob/main/assignments/06_submission_checklist.md)
