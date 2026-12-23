# 在本地接入 PresentBench

[数据集与许可](https://huggingface.co/datasets/PresentBench/PresentBench) · [上游固定版本](https://github.com/PresentBench/PresentBench/tree/e70ff01da962274e1e3cc03f77ec435ad66c5eb6)

本仓库不捆绑数据、评委答案或旧稿。先在数据集提交历史选定并记录 DATA_REVISION。上游代码 SHA 与 Hugging Face 数据 revision 不能混用。以下命令从 SlideDuet 根目录执行，按上游建议用独立 Python 3.11 环境安装相关依赖。将命令中的大写占位符替换成真实值。

```shell
git clone https://github.com/PresentBench/PresentBench.git private/PresentBench
git -C private/PresentBench checkout e70ff01da962274e1e3cc03f77ec435ad66c5eb6
python -m pip install -r private/PresentBench/requirements.txt
python private/PresentBench/scripts/download_data.py --revision DATA_REVISION --data_root private/pb
```

按 [研究方案](../docs/research_plan.md) 第 3 节逐题检查。把上游实际三层相对路径 domain/source/case 替换 CASE_PATH，路径有空格时包引号。ACA、ECO、EDU 仅是本组槽位。导出到新的隔离目录，生成侧只收到 material 文件和 instructions.md。不要把评测目录作为 Agent 工作区。

```shell
python scripts/presentbench_case.py --data private/pb --case "CASE_PATH" --out private/input/ACA --export-input
```

本版适配器按固定版本下载脚本检查 generation_task/instructions.md、judge_prompt.json、领域级 common_judge_prompt.json 和 judge_weights.yaml。某些数据说明使用不同文件名，若检查失败先核实版本。材料只能在授权条件下处理。原题的评分文件留在评测端，参见 [单题评分](../evaluation/README.md)。
