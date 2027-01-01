# SlideDuet
An Empirical Study of Human-AI Collaboration in Presentation Generation

[中文首页](README_zh.md) · [Team update · v2](assignments/UPDATE_v2.md) · [Protocol](docs/research_plan.md) · [Assignments](assignments/)

**Can two slides from a previous deck help an agent design a better presentation?** We compare delivery time, AI checklist scores and audience preferences across three tasks.

**[Public slides (PDF, Chinese)](reports/SlideDuet.pdf) · [First-draft analysis](reports/analysis54.md) · [Human evaluation](reports/human_evaluation.md)**

[Results for all 54 drafts](results/README.md) · [Paired data](analysis/paired.csv) · [Anonymous survey summaries](results/human/)

All 54 runs produced usable decks. Across the 12 task and reference conditions shared by the three selected workflows, HTML and PowerPoint COM both averaged 87.50/100 on the AI checklist. HTML took 128 seconds less per deck on average.

Providing two slides from reference set A added 169 seconds on average across nine matched comparisons. One score rose, six held steady and two fell. Across all three amounts in set A, 26 of 27 runs took longer than their matched baseline. Each condition ran once.

The offline blind study collected 102 votes on 51 pairs from 20 questionnaires. When Keynote used two slides from set A or B, its checklist scores matched across sets on all three tasks. Compared with the same drafts made without references, the drafts using set A received a 16.7% preference share and those using set B received 66.7%. Each share is based on six votes, with ties worth half a vote.

A separate online survey collected eight questionnaires covering 41 comparisons. Respondents rated how strongly each of the two versions looked like AI output, giving 82 ratings in all.

We did not measure paired editing time, so the study cannot estimate labor savings.

## Course study v2

The requested Codex setting is **6.3 Astra / High**. Operators log the actual UI selection. Image generation and Skydive have their own execution layers, so we treat them as system comparisons. Each run produces the entire English 16:9 deck in 15 minutes. The three [PresentBench](https://github.com/PresentBench/PresentBench) tasks target 16, 15 and 21 slides.

| Phase | Design | Completed runs |
|---|---|---:|
| Screening | Six [workflows](methods/) × three tasks with no added reference | 18 |
| Main study | Three selected workflows × three tasks × three doses of reference set A | 27 |
| Robustness | AppleScript + Keynote (T4) × three tasks × three doses of set B | 9 |

Half-shot means two historical body-slide PNGs. One-shot uses all visible pages from their parent deck. Few-shot adds one more deck. Both sets share the same baseline. Each comparison uses the same three tasks, with one attempt per cell. T4 retained a reserved place. See the [selection record](results/README.md) for the eligibility change after screening and the limits of the comparison.

## Offline quick start

Use Python 3.9+ at the repository root. These commands check the anonymous public results, run the tests, build a schedule and show one prompt. They do not open desktop apps, spend model credits or generate slides.

```sh
python scripts/check_p0.py
python scripts/check_stage2.py
python scripts/check_human.py
python -m unittest discover -s tests -v
python scripts/study.py plan private/s1
python scripts/prompt.py ECO-R1-T5-P0
```

See [data access](data/README.md), [scheduling](experiments/README.md), [prompt construction](prompts/README.md), [blind voting](human_eval/README.md), [scoring](evaluation/README.md) and [analysis](analysis/README.md). The evaluator has separate dependencies. Upstream tasks, instructor decks and individual votes stay outside public commits. The subset and additional constraints preclude leaderboard comparisons.

For contributions, use a branch or fork, a reproducible example and failure tests. See [third-party terms](THIRD_PARTY.md) and the [license for our own code](LICENSE).
