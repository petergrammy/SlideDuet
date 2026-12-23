"""Produce one record per blind pair. Keep the output private until redacted."""
import argparse
from study import read, save


def tally(votes, key):
    refs={k['pair']:k for k in key}
    if len(refs)!=len(key):
        raise ValueError('Duplicate pair keys')
    counts={q:dict(win=0,tie=0,loss=0,unknown=0,pending=0) for q in refs}
    seen=set()
    for row in votes:
        q=row['pair']
        k=refs[q]
        pair=(q,row['rater'])
        if pair in seen:
            raise ValueError('Duplicate ballot')
        seen.add(pair)
        if {row['left'],row['right']}!={k['ref_code'],k['alt_code']}:
            raise ValueError('Unexpected blind IDs')
        v=row['vote'].strip()
        if v in ('L','R'):
            winner=row['left' if v=='L' else 'right']
            result='win' if winner==k['alt_code'] else 'loss'
        else:
            result={'T':'tie','U':'unknown','':'pending'}[v]
        counts[q][result]+=1
    for q,c in counts.items():
        if sum(c.values())!=2:
            raise ValueError('Keep two assigned rows, even for missing votes')
        n=c['win']+c['tie']+c['loss']
        score=(c['win']+.5*c['tie'])/n if n else ''
        yield dict(pair=q,reference=refs[q]['reference'],variant=refs[q]['variant'],
                   **c,valid=n,preference=score)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('votes','key','out'):
        p.add_argument(arg)
    a=p.parse_args()
    rows=list(tally(read(a.votes),read(a.key)))
    if not rows:
        p.error('No comparable pairs')
    save(a.out,rows)
