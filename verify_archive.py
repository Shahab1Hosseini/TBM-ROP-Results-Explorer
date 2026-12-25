"""Verify archived data and metrics without importing/training any ML model."""
import csv, json, math, statistics, re, hashlib, sys
from pathlib import Path
D=Path(__file__).resolve().parent
A=json.loads((D/'archive.json').read_text()); records=A['records']; models=A['models']; features=A['features']; reference=A['metrics']
assert len(records)==151 and {r['sample'] for r in records}==set(range(1,152))
assert len({tuple(r['inputs'][f] for f in features) for r in records})==151
assert all(set(r['predictions'])==set(models) and all(math.isfinite(v) for v in [r['observed'],*r['inputs'].values(),*r['predictions'].values()]) for r in records)
with (D/'archived_predictions.csv').open(newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==len(records)
for r,c in zip(records,rows):
    assert int(c['Sample'])==r['sample'] and c['Split']==r['phase'] and float(c['Measured_ROP'])==r['observed']
    assert all(float(c[f])==r['inputs'][f] for f in features)
    assert all(float(c[m])==r['predictions'][m] for m in models)
# The self-contained HTML data must exactly match the audit archive.
embedded=re.search(r'<script type="application/json" id="archive-data">(.*?)</script>',(D/'index.html').read_text(),re.S)
assert embedded and json.loads(embedded.group(1))==A
for phase,n in [('Train',121),('Test',30)]:
    s=[r for r in records if r['phase']==phase]; assert len(s)==n
    y=[r['observed'] for r in s]; mean=statistics.mean(y); sst=sum((v-mean)**2 for v in y)
    for m in models:
        p=[r['predictions'][m] for r in s]; e=[a-b for a,b in zip(y,p)]
        metric={'r2':statistics.correlation(y,p)**2,'NSE':1-sum(v*v for v in e)/sst,'RMSE':math.sqrt(sum(v*v for v in e)/n),'MAE':sum(abs(v) for v in e)/n,'VAF':100*(1-statistics.pvariance(e)/statistics.pvariance(y))}
        for k,v in metric.items(): assert math.isclose(v,reference[phase][m][k],rel_tol=0,abs_tol=1e-10),(phase,m,k,v,reference[phase][m][k])
        print(f'{phase:5} {m:8}  r²={metric["r2"]:.4f}  NSE={metric["NSE"]:.4f}  RMSE={metric["RMSE"]:.4f}  MAE={metric["MAE"]:.4f}  VAF={metric["VAF"]:.2f}%')
example=json.loads((D/'example_input.json').read_text()); matches=[r for r in records if r['inputs']==example['inputs']]
assert len(matches)==1 and matches[0]['sample']==example['sample'] and matches[0]['predictions'][example['model']]==example['expected_archived_rop_m_per_h']
for arg in sys.argv[1:]:
    p=Path(arg); assert A['source_sha256'].get(p.name)==hashlib.sha256(p.read_bytes()).hexdigest(),f'Source file identity differs: {p.name}'
print('PASS: 151 records, 755 unmodified archived predictions, 50 metric values, sample 2 example, and self-contained GUI data.')
