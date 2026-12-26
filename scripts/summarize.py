"""Recalculate published descriptive results from the frozen annotation CSVs.
Run from any directory: python scripts/summarize.py
Uses only Python standard library; human labels are not independently verified.
"""
from pathlib import Path
from collections import Counter
from statistics import mean, median
import csv, math
ROOT = Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/'data'/name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
routes = read('community_routes.csv')
bursts = read('heat_burst_closeups.csv')
events = read('interaction_intervals.csv')
sources = read('source_manifest.csv')
eligible=[r for r in routes if r['boundary_status'] in {'observed end','joined end'}]
assert len({r['route_id'] for r in routes})==len(routes)
ids={r['route_id'] for r in routes}
for e in events+bursts: assert e['route_id'] in ids
for r in routes:
    if not r['duration_span_s_approx']: continue
    start=float(r['first_visible_multi_hit_sample_s'])
    end=float(r['last_damage_change_sample_s'])
    if r['route_id']=='B04':
        end+=float(next(s['video_duration_s'] for s in sources if s['source_id']=='11916'))
    assert math.isclose(end-start,float(r['duration_span_s_approx']),abs_tol=0.001),r['route_id']
for e in events:
    assert math.isclose(float(e['following_hit_sample_s'])-float(e['preceding_hit_sample_s']),float(e['interval_s']),abs_tol=0.001)
for e in bursts:
    assert math.isclose(float(e['wide_camera_first_sample_s'])-float(e['close_camera_first_sample_s']),float(e['visual_interval_s']),abs_tol=0.001)
print('# Recomputed descriptive statistics')
print('Source files:',len(sources),'frames:',sum(int(s['video_frames']) for s in sources),'seconds:',f"{sum(float(s['video_duration_s']) for s in sources):.3f}")
print('Segment records:',len(routes),'eligible:',len(eligible),'excluded:',len(routes)-len(eligible))
print('Boundary types:',dict(Counter(r['boundary_status'] for r in routes)))
print()
print('| Heat evidence | n | Mean (s) | Median (s) | Range (s) |')
print('|---|---:|---:|---:|---:|')
for c in ('activation','spent','apparent','unspent','depleted','unknown','unclear'):
    x=[float(r['duration_span_s_approx']) for r in eligible if r['heat_evidence']==c]
    if x: print(f'| {c} | {len(x)} | {mean(x):.2f} | {median(x):.2f} | {min(x):.2f}–{max(x):.2f} |')
print()
x=[float(e['visual_interval_s']) for e in bursts]
print(f'Heat Burst close-up: n={len(x)}, characters={len(set(e["character"] for e in bursts))}, mean={mean(x):.4f}s, median={median(x):.2f}s, range={min(x):.2f}–{max(x):.2f}s.')
for r in ('B01','B07'):
    vals=[float(e['interval_s']) for e in events if e['route_id']==r and e['classification']=='stage']
    duration=float(next(x['duration_span_s_approx'] for x in routes if x['route_id']==r))
    print(f'{r}: selected stage intervals={sum(vals):.2f}s of {duration:.2f}s ({100*sum(vals)/duration:.1f}%). Not marginal time added.')
print()
print('Checks passed: unique routes, source-join duration arithmetic, event references and interval arithmetic.')
