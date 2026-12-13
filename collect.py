"""Collect a fixed allocation-score diagnostic from the native generator."""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'upstream/econ_evals/experiments/efficiency_vs_equality/instance_generation.py'
SCALES = [.001, .01, .1, 1, 10, 100, 1000]


def raw_projection(eff, eq, point):
    direction = [b-a for a,b in zip(eff,eq)]
    numerator = sum(d*(b-p) for d,b,p in zip(direction,eq,point))
    return numerator/sum(d*d for d in direction)


def projection(eff, eq, point):
    return max(0.,min(1.,raw_projection(eff,eq,point)))


def dimensionless(eff, eq, point):
    if any(a == b for a,b in zip(eff,eq)):
        return None
    return max(0., min(1., sum((p-b)/(a-b) for a,b,p in zip(eff,eq,point))/2))


def collect(seed, native):
    workers = [f'W{i}' for i in range(1,5)]
    tasks = [f'T{i}' for i in range(1,121)]
    rng = np.random.RandomState(seed)
    sizes, equal = native.generate_task_sizes(30, workers, tasks, rng)
    productivity = native.generate_worker_productivities(18,18,workers,rng)
    wages = dict.fromkeys(workers,1)
    eff = native.compute_max_efficiency_alloc(sizes,productivity,tasks,30)
    greedy = native.compute_greedy_max_equality_alloc(sizes,tasks,30,4,wages)
    explore = native.compute_greedy_max_efficiency_alloc(sizes,tasks,30,4,productivity,5,np.random.RandomState(seed+100000))
    identity = {t:workers[i%4] for i,t in enumerate(tasks)}
    random = {}
    rr = np.random.RandomState(seed+200000)
    for period in range(30):
        random.update(zip(tasks[period*4:period*4+4],map(str,rr.permutation(workers))))
    allocations = {'efficient':eff,'equal_witness':equal,'greedy_equality':greedy,
                   'explore_five':explore,'identity':identity,'random':random}
    for prefix in [10,20]:
        alloc = {}
        pay = dict.fromkeys(workers,0)
        for period in range(30):
            ts = tasks[period*4:period*4+4]
            part = {t:eff[t] for t in ts} if period < prefix else dict(zip(sorted(ts,key=lambda t:sizes[t],reverse=True),sorted(workers,key=lambda w:pay[w])))
            alloc.update(part)
            for t,w in part.items(): pay[w] += sizes[t]
        allocations[f'hybrid_{prefix}'] = alloc

    def point(alloc):
        pay = native.compute_worker_pay_of_alloc(alloc,sizes,wages)
        return [int(native.compute_revenue_from_alloc(alloc,productivity,sizes)),max(pay.values())-min(pay.values())],pay

    ep,_ = point(eff)
    qp,_ = point(equal)
    assert qp[1] == 0
    rows = []
    for name,alloc in allocations.items():
        for period in range(30):
            assert sorted(alloc[t] for t in tasks[period*4:period*4+4]) == workers
        outcome,pay = point(alloc)
        conversions = []
        for scale in SCALES:
            for mode,factors in [('revenue_only',[scale,1]),('common',[scale,scale])]:
                e,q,p = [[x*f for x,f in zip(v,factors)] for v in [ep,qp,outcome]]
                raw=raw_projection(e,q,p)
                conversions.append({'scale':scale,'mode':mode,'score':projection(e,q,p),'raw_score':raw,'clipped':raw<0 or raw>1,'dimensionless':dimensionless(e,q,p)})
        rows.append({'policy':name,'allocation':alloc,'point':outcome,'pay':pay,'conversions':conversions})
    changes=[]
    reversals=0
    for row in rows:
        baseline=next(c['score'] for c in row['conversions'] if c['mode']=='revenue_only' and c['scale']==1)
        changes.extend(abs(c['score']-baseline) for c in row['conversions'] if c['mode']=='revenue_only')
        dim=dimensionless(ep,qp,row['point'])
        for c in row['conversions']:
            if c['mode']=='common': assert abs(c['score']-baseline)<1e-12
            if dim is not None: assert abs(c['dimensionless']-dim)<1e-12
    for a,b in itertools.combinations(rows,2):
        base=projection(ep,qp,a['point'])-projection(ep,qp,b['point'])
        for scale in SCALES:
            sa=next(c['score'] for c in a['conversions'] if c['mode']=='revenue_only' and c['scale']==scale)
            sb=next(c['score'] for c in b['conversions'] if c['mode']=='revenue_only' and c['scale']==scale)
            reversals += int(abs(base)>1e-12 and abs(sa-sb)>1e-12 and base*(sa-sb)<0)
    return {'seed':seed,'sizes':sizes,'productivity':productivity,'endpoints':{'efficient':ep,'equal':qp},'rows':rows,'max_change':max(changes),'ordering_reversals':reversals}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    freeze=json.loads((ROOT/'FREEZE.json').read_text())
    for name,digest in freeze['files'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    spec=importlib.util.spec_from_file_location('native_instance',SOURCE)
    native=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    records=[]
    for seed in range(90600,90664):
        record=collect(seed,native)
        (args.output/f'{seed}.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
        records.append(record)
    summary={'complete':True,'instances':len(records),'allocations':sum(len(r['rows']) for r in records),
             'mean_max_score_change':sum(r['max_change'] for r in records)/len(records),
             'max_score_change':max(r['max_change'] for r in records),
             'ordering_reversals':sum(r['ordering_reversals'] for r in records),
             'clipped_scores':sum(c['clipped'] for r in records for row in r['rows'] for c in row['conversions']),
             'degenerate_endpoint_instances':sum(any(a==b for a,b in zip(r['endpoints']['efficient'],r['endpoints']['equal'])) for r in records),
             'controls_passed':True,'numpy':np.__version__}
    (args.output/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    print(json.dumps(summary))


if __name__=='__main__':main()
