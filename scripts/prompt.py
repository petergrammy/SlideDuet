"""Render the exact English text for one v2 assignment. No model call."""
import argparse
import json
from pathlib import Path

from study import OWNERS, plan, followup

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT/'configs/freeze.example.json').read_text(encoding='utf-8'))
TEXT = json.loads((ROOT/'prompts/templates.json').read_text(encoding='utf-8'))


def render(run_id):
    possible = plan(OWNERS, ['P0']) + followup(OWNERS)
    row = next((r for r in possible if r['run_id'] == run_id), None)
    if row is None:
        raise ValueError('Unknown v2 run ID. Use the exact ID from your schedule.')
    strategy = row['strategy']
    desc = TEXT['zero']
    if strategy != 'P0':
        group = run_id.split('-')[-1]
        desc = TEXT['demo'].format(count=CFG['demo_counts'][group][strategy],
                                   source=TEXT['sources'][strategy])
    common = TEXT['common'].format(pages=CFG['cases'][row['task']]['pages'],
                                   strategy=desc)
    if strategy != 'P0':
        common = common.replace(
            'Use only material.pdf and the original instructions.md in this run folder.',
            'Use only material.pdf and the original instructions.md for factual content.'
        ).replace('No external research or external examples.',
                  'Use only the assigned local visual references. Do not search the web.')
    return '\n\n'.join([common, TEXT['tools'][row['tool']], TEXT['end']])


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('run_id')
    args = p.parse_args()
    try:
        print(render(args.run_id), end='')
    except ValueError as exc:
        p.error(str(exc))
