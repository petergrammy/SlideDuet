# SlideDuet
An Empirical Study of Human-AI Collaboration in Presentation Generation

[中文首页](README_zh.md) · [Team update · v2](assignments/UPDATE_v2.md) · [Protocol](docs/research_plan.md) · [Assignments](assignments/)

**Can two slides from a previous deck help an agent design a better presentation?** We measure delivery, factual quality, blind preference, human effort and object-level editability.

**26 December 2026 · [Baseline results and review log](results/README.md)**

All 18 no-reference decks were delivered. Scores use an AI-reviewed checklist for three tasks. The 36 follow-up runs are scheduled. Human preferences and the effect of references remain unmeasured.

## Course study v2

The requested Codex setting is **6.3 Astra / High**. Operators log the actual UI selection. Image generation and Skydive have their own execution layers, so we treat them as system comparisons. Each run produces the entire English 16:9 deck in 15 minutes. The three [PresentBench](https://github.com/PresentBench/PresentBench) tasks target 16, 15 and 21 slides.

| Phase | Design | Planned runs |
|---|---|---:|
| Screening | Six [workflows](methods/) × three tasks with no added reference | 18 |
| Main study | Three selected workflows × three tasks × three doses of reference set A | 27 |
| Robustness | AppleScript + Keynote (T4) × three tasks × three doses of set B | 9 |

Half-shot means two historical body-slide PNGs. One-shot uses all visible pages from their parent deck. Few-shot adds one more deck. Both sets share the same baseline. The plan calls for 54 runs across three distinct tasks, one attempt per cell. Selection is conditional on eligibility and at least one successful baseline. T4 has a reserved place if qualified. If it fails to qualify, omit the robustness study.

## Offline quick start

Use Python 3.9+ at the repository root. These commands test synthetic fixtures, build the schedule and show a single prompt. They do not open desktop apps, spend model credits or generate slides.

```sh
python -m unittest discover -s tests -v
python scripts/study.py plan private/s1
python scripts/prompt.py ECO-R1-T5-P0
```

See [data access](data/README.md), [scheduling](experiments/README.md), [prompt construction](prompts/README.md), [blind voting](human_eval/README.md), [scoring](evaluation/README.md) and [analysis](analysis/README.md). The evaluator has separate dependencies. Upstream tasks, instructor decks and individual votes stay outside public commits. The subset and additional constraints preclude leaderboard comparisons.

For contributions, use a branch or fork, a reproducible example and failure tests. See [third-party terms](THIRD_PARTY.md) and the [license for our own code](LICENSE).
