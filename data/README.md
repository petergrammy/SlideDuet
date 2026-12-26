# PresentBench 三题

[数据集及条款](https://huggingface.co/datasets/PresentBench/PresentBench) · [上游代码](https://github.com/PresentBench/PresentBench/tree/e70ff01da962274e1e3cc03f77ec435ad66c5eb6) · [题目与哈希](../configs/freeze.example.json)

已拿到组内包的执行者直接按 [操作卡](../assignments/05_experiment_protocol.md) 使用，无需再次下载。复现时在仓库根目录用 Python 3.11 先列出地址，再按需下载。须有网络及相应使用权限。

```shell
python scripts/fetch_presentbench.py --list
python scripts/fetch_presentbench.py --out private/presentbench-three
```

固定数据版本 `3c6e01f563165d3a364a459f9777cd7286f42cd8`，只取 ACA、ECO、EDU 及评测依赖。验证原 PDF 哈希，生成 manifest.json。目标目录必须尚不存在。正式制作只给 input/ 下对应题目的两个文件。pb/ 含评委信息，仅交评分端。上游程序另行安装。

```shell
git clone https://github.com/PresentBench/PresentBench.git private/PresentBench
git -C private/PresentBench checkout e70ff01da962274e1e3cc03f77ec435ad66c5eb6
```

[评测说明](../evaluation/README.md) · [第三方材料](../THIRD_PARTY.md)。原始材料和评分清单不提交到公共仓库。
