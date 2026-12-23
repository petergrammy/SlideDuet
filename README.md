# SlideDuet
An Empirical Study of Human-AI Collaboration in Presentation Generation

[中文首页](README_zh.md) · [研究方案](docs/research_plan.md) · [Team briefs](assignments/) · [Experiment schedule](experiments/stage1.csv)

**What does it cost to let a human design the first two body slides?** We compare authoring workflows on the same source material and measure when a more consistent draft actually saves human effort. A slide that looks good on a projector may still be difficult to edit minutes before a talk.

**Status · Study protocol and offline tools.** No participant votes, model outputs or empirical findings have been collected in this repository. The research protocol and team briefs are in Chinese.

## Study design

| Stage | Conditions | Planned runs |
|---|---|---:|
| 1 · Screen tools | Six workflows, no design example, three PresentBench tasks, two repetitions | 36 |
| 2 · Compare demonstrations | Three eligible workflows, three additional strategies, same tasks and repetitions | 54 |

The second stage reuses 18 baseline runs. The target is 90 generation attempts, not 90 independent tasks. The AppleScript workflow has a reserved place if eligible. The other slots follow a [predefined selection rule](docs/research_plan.md). Results will be conditional on that selection.

- **Tools** include python-pptx, direct page images to PDF, HTML/CSS, AppleScript with Keynote, Windows COM with PowerPoint and Skydive with Keynote. Image synthesis and Skydive introduce different capabilities, so we report them as system comparisons.
- **Demonstrations** include no example, two human-designed pages inside the target deck (Half-shot), one prior deck or three prior decks.
- **Evidence** combines full-deck evaluation, blinded comparison of common pages, edit probes and preparation plus repair time. [PresentBench](https://github.com/PresentBench/PresentBench) supplies tasks and rubrics. No claim of leaderboard comparability is intended.

## Quick start

Use Python 3.9+ for offline tools. Start at the repository root. These commands do not call a model or change any slides.

```sh
python -m unittest discover -s tests -v
python scripts/study.py plan private/s1
```

Start with the [schedule](experiments/README.md), then review [data setup](data/README.md), [prompts](prompts/README.md), [evaluation](evaluation/README.md), [blind ballots](human_eval/README.md) and [analysis](analysis/README.md). The live evaluator requires separate upstream dependencies and authorized API access. The method folders document contracts for each operator. They do not implement automated desktop agents.

## Working together

Keep private files outside public commits. Open a focused pull request from the assigned branch or a fork, including a reproducible example and failure cases. See [third-party terms](THIRD_PARTY.md) and the [license for our own code](LICENSE).
