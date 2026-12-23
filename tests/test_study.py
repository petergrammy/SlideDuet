"""Synthetic fixtures only. No network, Office, credits or participant records."""
import unittest
import tempfile
import sys
import json
import re
from collections import Counter
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import study
import tally
import presentbench_case as pb


def complete(rows):
    for r in rows:
        r.update(status='ok',seconds='10',score100='70')
    return rows


class StudyTests(unittest.TestCase):
    def setUp(self):
        self.one=complete(study.plan(study.OWNERS,['P0']))
        self.short=study.promote(self.one,study.OWNERS)
        self.two=complete(study.plan(self.short,study.NEW))

    def test_schedule(self):
        self.assertEqual(study.read(ROOT/'experiments/stage1.csv'),
                         study.plan(study.OWNERS,['P0']))
        self.assertEqual(Counter(r['owner'] for r in self.one),dict(Lead=24,B=6,C=6))
        self.assertEqual(len(self.one+self.two),90)

    def test_selection(self):
        self.assertEqual(self.short,['T4','T1','T2'])
        for r in self.one:
            if r['tool']=='T4':
                r.update(status='failed',score100='0')
            elif r['tool']=='T5':
                r['score100']='99'
        self.assertEqual(study.promote(self.one,study.OWNERS),['T5','T1','T2'])

    def test_bad_rows(self):
        for key,value in [('seconds','-1'),('score100','nan'),('status','planned'),
                          ('repeat','3'),('score100','101'),('status','failed')]:
            broken=[dict(r) for r in self.one]
            broken[0][key]=value
            with self.assertRaises(ValueError):
                study.promote(broken,study.OWNERS)
        for broken in [self.one[:-1],self.one+[self.one[0]]]:
            with self.assertRaises(ValueError):
                study.promote(broken,study.OWNERS)

    def test_ballots(self):
        votes,key,skips=study.ballots(self.one+self.two,self.short,101)
        self.assertEqual((len(votes),len(key),len(skips)),(168,84,0))
        self.assertEqual(set(Counter(v['rater'] for v in votes).values()),{8,9})
        for k in key:
            a,b=[v for v in votes if v['pair']==k['pair']]
            self.assertNotEqual(a['rater'],b['rater'])
            self.assertEqual((a['left'],a['right']),(b['right'],b['left']))
        self.assertEqual(len({k['reference'] for k in key}|{k['variant'] for k in key}),90)

    def test_abbreviated(self):
        rows=complete(study.plan(study.OWNERS,['P0'],1))
        short=study.promote(rows,study.OWNERS,1)
        rows+=complete(study.plan(short,study.NEW,1))
        self.assertEqual(len(rows),45)
        self.assertEqual(len(study.ballots(rows,short,23,1)[0]),84)

    def test_missing_pair(self):
        self.two[0].update(status='failed',score100='')
        votes,key,skip=study.ballots(self.one+self.two,self.short,5)
        self.assertEqual((len(skip),len(key),len(votes)),(1,83,166))

    def test_tally(self):
        v,k,_=study.ballots(self.one+self.two,self.short,3)
        x=[i for i in v if i['pair']==k[0]['pair']]
        for i in x:
            i['vote']='L' if i['left']==k[0]['alt_code'] else 'R'
        def score():
            return next(tally.tally(x,k[:1]))['preference']
        self.assertEqual(score(),1)
        x[0]['vote']='T'
        self.assertEqual(score(),.75)
        x[1]['vote']='U'
        self.assertEqual(score(),.5)
        x[0]['vote']=''
        self.assertEqual(score(),'')
        x[0]=x[1]
        with self.assertRaises(ValueError):
            score()

    def test_isolated_input(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for f in ('a/b/c/material.pdf','a/b/c/generation_task/instructions.md',
                      'a/b/c/generation_task/judge_prompt.json','a/judge_weights.yaml',
                      'a/common_judge_prompt.json'):
                p=root/f
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_text('fixture')
            with patch.object(sys,'argv',['pb','--data',d,'--out',str(root/'out'),
                                         '--case','a/b/c','--export-input']):
                pb.main()
            self.assertEqual({p.name for p in (root/'out').iterdir()},
                             {'material.pdf','instructions.md'})
            with self.assertRaises(ValueError):
                pb.inspect(root,'../a/b/c')

    def test_links(self):
        for path in ROOT.rglob('*.md'):
            if 'private' in path.parts or '.venv' in path.parts:
                continue
            for href in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
                prefix='https://github.com/petergrammy/SlideDuet/blob/main/'
                if href.startswith(prefix):
                    self.assertTrue((ROOT/href[len(prefix):]).exists(),href)
                elif not href.startswith('https://'):
                    self.assertTrue((path.parent/href).exists(),href)
        for conf in (ROOT/'configs').glob('*.json'):
            json.loads(conf.read_text(encoding='utf-8'))
