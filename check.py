"""Independent exact-rational reconstruction; does not import the collector."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def score(e,q,p,units,normalized=False):
    if normalized:
        if any(a==b for a,b in zip(e,q)):return None
        raw=sum(F(x-b,a-b) for a,b,x in zip(e,q,p))/2
    else:
        diff=[F(a-b)*u for a,b,u in zip(e,q,units)]
        off=[F(x-b)*u for x,b,u in zip(p,q,units)]
        raw=sum(a*b for a,b in zip(diff,off))/sum(x*x for x in diff)
    return min(F(1),max(F(0),raw))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('directory',type=Path);args=parser.parse_args()
    files=sorted(args.directory.glob('[0-9]*.json'))
    assert len(files)==64
    comparisons=0;clipped=0;changes=[];reversals=0;strict_clips=0
    for path in files:
        r=json.loads(path.read_text());assert r['seed']==int(path.stem)
        assert len(r['sizes'])==120 and sum(r['sizes'].values())==7200
        workers=sorted(r['productivity']);assert sorted(r['productivity'].values())==[1,7,13,19]
        e,q=r['endpoints']['efficient'],r['endpoints']['equal']
        maxchange=F(0)
        for row in r['rows']:
            pay=dict.fromkeys(workers,0);revenue=0
            for period in range(30):
                ts=[f'T{i}' for i in range(4*period+1,4*period+5)]
                assert sorted(row['allocation'][t] for t in ts)==workers
                # Rearrangement inequality gives a separately reconstructed revenue endpoint.
                if row['policy']=='efficient':
                    assert sum(r['sizes'][t]*r['productivity'][row['allocation'][t]] for t in ts)==sum(a*b for a,b in zip(sorted(r['sizes'][t] for t in ts),[1,7,13,19]))
            for task,worker in row['allocation'].items():
                size=r['sizes'][task];pay[worker]+=size;revenue+=size*int(r['productivity'][worker])
            p=[revenue,max(pay.values())-min(pay.values())]
            assert p==row['point'] and pay==row['pay']
            if row['policy']=='efficient':assert p==e
            if row['policy']=='equal_witness':assert p==q and p[1]==0
            baseline=score(e,q,p,[F(1),F(1)])
            dim=score(e,q,p,None,True)
            for c in row['conversions']:
                factor=F(str(c['scale']));units=[factor,F(1)] if c['mode']=='revenue_only' else [factor,factor]
                expected=score(e,q,p,units)
                d=[F(a-b)*u for a,b,u in zip(e,q,units)]
                v=[F(x-b)*u for x,b,u in zip(p,q,units)]
                raw=sum(a*b for a,b in zip(d,v))/sum(x*x for x in d)
                assert abs(float(raw)-c['raw_score'])<1e-12
                assert c['clipped']==(raw<0 or raw>1)
                strict_clips+=int(raw<0 or raw>1)
                assert abs(float(expected)-c['score'])<1e-12
                assert (dim is None and c['dimensionless'] is None) or abs(float(dim)-c['dimensionless'])<1e-12
                if c['mode']=='common':assert expected==baseline
                else:maxchange=max(maxchange,abs(expected-baseline))
                comparisons+=1;clipped+=expected in [0,1]
        assert abs(float(maxchange)-r['max_change'])<1e-12
        # Count order changes independently using exact arithmetic and the registered tie tolerance.
        import itertools
        local=0
        for a,b in itertools.combinations(r['rows'],2):
            base=score(e,q,a['point'],[F(1),F(1)])-score(e,q,b['point'],[F(1),F(1)])
            for factor in map(F,['.001','.01','.1','1','10','100','1000']):
                delta=score(e,q,a['point'],[factor,F(1)])-score(e,q,b['point'],[factor,F(1)])
                local+=int(abs(base)>F('1e-12') and abs(delta)>F('1e-12') and base*delta<0)
        assert local==r['ordering_reversals'];reversals+=local;changes.append(float(maxchange))
    summary=json.loads((args.directory/'summary.json').read_text())
    assert summary['complete'] and summary['instances']==64 and summary['allocations']==512
    assert abs(sum(changes)/64-summary['mean_max_score_change'])<1e-12
    assert abs(max(changes)-summary['max_score_change'])<1e-12
    assert reversals==summary['ordering_reversals']
    assert strict_clips==summary['clipped_scores']
    for name,digest in json.loads((ROOT/'FREEZE.json').read_text())['files'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
    print(json.dumps({'independent_check':'passed','instances':64,'exact_score_comparisons':comparisons,'scores_at_bounds':clipped,'ordering_reversals':reversals}))


if __name__=='__main__':main()
