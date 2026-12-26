"""Offline scheduling, routing and counterbalanced blind ballots for SlideDuet."""
import argparse
import csv
import itertools
import random
import statistics
import math
from pathlib import Path

OWNERS = dict(T1='C', T2='Lead', T3='Lead', T4='Lead', T5='B', T6='Lead')
TASKS = ('ACA', 'ECO', 'EDU')
NEW = ('P2', 'P4', 'P5')
FIELDS = 'run_id task repeat tool strategy owner status score100 seconds'.split()
SEED = 20261223


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def save(path, rows, fields=None):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields or list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def plan(tools, strategies, rounds=1, *, group=None):
    if rounds != 1:
        raise ValueError("v2 uses one round per condition")
    if group is None:
        group = "" if list(strategies) == ["P0"] else "A"
    if group not in ("", "A", "B") or bool(group) == ("P0" in strategies):
        raise ValueError("P0 is shared, demonstrations must use A or B")
    rng = random.Random(SEED)
    rows = []
    for r in range(1, rounds + 1):
        batch = list(itertools.product(TASKS, tools, strategies))
        rng.shuffle(batch)
        for task, tool, p in batch:
            run = f'{task}-R{r}-{tool}-{p}' + ('-' + group if group else '')
            rows.append(dict(zip(FIELDS, [run,task,str(r),tool,p,OWNERS[tool],'planned','',''])))
    return rows


def validate(rows, expected):
    index = {r['run_id']:r for r in rows}
    if len(rows) != len(index) or set(index) != {r['run_id'] for r in expected}:
        raise ValueError('Duplicate, missing or unexpected run ID')
    for e in expected:
        r = index[e['run_id']]
        if any(r[k] != e[k] for k in FIELDS[:6]):
            raise ValueError('Changed assignment '+e['run_id'])
        if r['status'] not in ('ok','failed'):
            raise ValueError('Resolve all pending rows first')
        s = float(r['seconds'])
        if not math.isfinite(s) or s < 0:
            raise ValueError('Invalid duration')
        if r['status']=='ok' and not 0 <= float(r['score100']) <= 100:
            raise ValueError('Invalid score')
        if r['status']=='failed' and r['score100'] and float(r['score100']) != 0:
            raise ValueError('Failed attempts score zero')
    return index


def promote(rows, eligible, rounds=1):
    validate(rows,plan(OWNERS,['P0'],rounds))
    if not set(eligible) <= set(OWNERS):
        raise ValueError('Unknown tool')
    ranked=[]
    for t in sorted(set(eligible)):
        group=[r for r in rows if r['tool']==t]
        ok=[r for r in group if r['status']=='ok']
        if ok:
            score=sum(float(r['score100']) for r in ok)/len(group)
            ranked.append((-len(ok),-score,statistics.median(float(r['seconds']) for r in group),t))
    short=[t for _,_,_,t in sorted(ranked)]
    if 'T4' in short:
        short.remove('T4')
        short.insert(0,'T4')
    if not short:
        raise ValueError('No eligible workflow with a successful deck')
    return short[:3]


def followup(short, rounds=1):
    # Keep P0 shared. When feasible, interleave the two T4 styles.
    rows=plan(short, NEW, rounds, group='A')
    if 'T4' in short:
        rows+=plan(['T4'], NEW, rounds, group='B')
    random.Random(SEED+1).shuffle(rows)
    return rows


def ballots(rows, short, seed, rounds=1):
    idx=validate(rows,plan(OWNERS,['P0'],rounds)+followup(short,rounds))
    rng=random.Random(seed)
    codes=dict(zip(sorted(idx),rng.sample(range(100000,1000000),len(idx))))
    pairs=[]
    skipped=[]
    for task, rep in itertools.product(TASKS,range(1,rounds+1)):
        prefix=f'{task}-R{rep}-'
        controls=[('T4-P0',t+'-P0') for t in OWNERS if t!='T4']
        variants=[(t+'-P0',t+'-'+p+'-A') for t in short for p in NEW]
        if 'T4' in short:
            variants += [('T4-P0','T4-'+p+'-B') for p in NEW]
        for ref,alt in controls+variants:
            a,b=prefix+ref,prefix+alt
            if any(idx[i]['status']!='ok' for i in (a,b)):
                skipped.append(dict(reference=a,variant=b))
            else:
                pairs.append((a,b))
    rng.shuffle(pairs)
    # Each block of ten pairs goes to twenty distinct raters, with swapped sides.
    votes=[]
    for i,(a,b) in enumerate(pairs):
        if i%10==0:
            raters=list(range(1,21))
            rng.shuffle(raters)
        if rng.randrange(2):
            a,b=b,a
        for left,right in [(a,b),(b,a)]:
            votes.append(dict(rater=f'V{raters.pop():02}',pair=f'Q{i+1:03}',
                              left=codes[left],right=codes[right],vote=''))
    rng.shuffle(votes)
    votes.sort(key=lambda v:v['rater'])
    key=[dict(pair=f'Q{i+1:03}',reference=a,variant=b,ref_code=codes[a],alt_code=codes[b])
         for i,(a,b) in enumerate(pairs)]
    return votes,key,skipped


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('step',choices=['plan','advance','ballots'])
    parser.add_argument('out',type=Path)
    parser.add_argument('--stage1',type=Path)
    parser.add_argument('--stage2',type=Path)
    parser.add_argument('--rounds',type=int,choices=[1],default=1)
    parser.add_argument('--eligible',nargs='+',choices=sorted(OWNERS))
    parser.add_argument('--seed',type=int,help='Private blind randomization seed')
    a=parser.parse_args()
    if a.step=='plan':
        save(a.out/'stage1.csv',plan(OWNERS,['P0'],a.rounds))
        return
    if not (a.stage1 and a.eligible):
        parser.error('Pass completed --stage1 and --eligible tools')
    first=read(a.stage1)
    short=promote(first,a.eligible,a.rounds)
    print('Selected:',*short)
    if a.step=='advance':
        save(a.out/'stage2.csv',followup(short,a.rounds))
        return
    if not a.stage2 or a.seed is None:
        parser.error('Pass completed --stage2 and a private --seed')
    v,k,s=ballots(first+read(a.stage2),short,a.seed,a.rounds)
    save(a.out/'ballots.csv',v,'rater pair left right vote'.split())
    save(a.out/'PRIVATE_key.csv',k,'pair reference variant ref_code alt_code'.split())
    save(a.out/'skipped.csv',s,['reference','variant'])
    print(len(k),'pairs,',len(v),'votes,',len(s),'missing pairs')


if __name__=='__main__':
    main()
