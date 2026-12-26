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
import prompt
import fetch_presentbench as fetch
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
        self.two=complete(study.followup(self.short))

    def test_schedule(self):
        self.assertEqual(study.read(ROOT/'experiments/stage1.csv'),
                         study.plan(study.OWNERS,['P0']))
        self.assertEqual(Counter(r['owner'] for r in self.one),dict(Lead=12,B=3,C=3))
        self.assertEqual(len(self.one+self.two),54)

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
        self.assertEqual((len(votes),len(key),len(skips)),(102,51,0))
        self.assertEqual(set(Counter(v['rater'] for v in votes).values()),{5,6})
        for k in key:
            a,b=[v for v in votes if v['pair']==k['pair']]
            self.assertNotEqual(a['rater'],b['rater'])
            self.assertEqual((a['left'],a['right']),(b['right'],b['left']))
        self.assertEqual(len({k['reference'] for k in key}|{k['variant'] for k in key}),54)

    def test_without_t4(self):
        for row in self.one:
            if row['tool'] == 'T4':
                row.update(status='failed',score100='0')
        short=study.promote(self.one,study.OWNERS)
        self.assertEqual(short,['T1','T2','T3'])
        rows=self.one+complete(study.followup(short))
        self.assertEqual(len(rows),45)
        v,k,s=study.ballots(rows,short,23)
        self.assertEqual((len(v),len(k),len(s)),(54,27,15))

    def test_condition_sets(self):
        self.assertEqual(len(study.followup(['T1'])),9)
        self.assertEqual(len(study.followup(['T4'])),18)
        self.assertEqual(sum(r['run_id'].endswith('-B') for r in self.two),9)
        self.assertTrue(all(r['tool']=='T4' for r in self.two if r['run_id'].endswith('-B')))
        with self.assertRaises(ValueError):
            study.ballots(self.one+self.two+[self.two[0]],self.short,42)
        with self.assertRaises(ValueError):
            study.plan(study.OWNERS,['P0'],2)

    def test_settings_and_prompts(self):
        cfg=prompt.CFG
        run=json.loads((ROOT/'configs/run.example.json').read_text(encoding='utf-8'))
        self.assertEqual((cfg['codex_model'],cfg['effort']),('6.3 Astra','High'))
        self.assertEqual((run['expected_model'],run['expected_effort']),('6.3 Astra','High'))
        self.assertEqual(cfg['dataset_revision'],fetch.REVISION)
        for task,(path,digest) in fetch.CASES.items():
            case=cfg['cases'][task]
            self.assertEqual((case['case_path'],case['material_sha256']),(path,digest))
        for row in self.one+study.followup(study.OWNERS):
            name=row['run_id']
            txt=prompt.render(name)
            self.assertIn(str(cfg['cases'][row['task']]['pages'])+' slides',txt)
            self.assertIn('15 minutes',txt)
            if row['strategy']=='P0':
                self.assertNotIn('examples/',txt)
            else:
                count=cfg['demo_counts'][name[-1]][row['strategy']]
                self.assertIn(f'{count} PNGs in examples/',txt)
                self.assertNotIn('No external research or external examples.',txt)
        for bad in ('ECO-R1-T1-P2-B','ACA-R1-T4-P0-A','EDU-R1-T4-P4'):
            with self.assertRaises(ValueError):
                prompt.render(bad)

    def test_missing_pair(self):
        self.two[0].update(status='failed',score100='')
        votes,key,skip=study.ballots(self.one+self.two,self.short,5)
        self.assertEqual((len(skip),len(key),len(votes)),(1,50,100))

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
