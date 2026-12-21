#!/usr/bin/env python3
"""Recompute the current Data S10 counts from six public Data S8 tier columns."""
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'data'
p8=root/'Data_S8_494_Intervention_Evidence.csv'
p10=root/'Data_S10_Intervention_Frequency.csv'
with p8.open(encoding='utf-8-sig',newline='') as f: studies=list(csv.DictReader(f))
with p10.open(encoding='utf-8-sig',newline='') as f: families=list(csv.DictReader(f))
assert len(studies)==494
for item in families:
    k=item['final_tier_column'];n=Counter(study[k] for study in studies)
    assert set(n)<=set(['strict','scoped','none'])
    item['strict_count']=str(n['strict'])
    item['scope_qualified_count']=str(n['scoped'])
    item['accepted_count']=str(n['strict']+n['scoped'])
    item['denominator']='494'
with p10.open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(families[0]));w.writeheader();w.writerows(families)
print('Regenerated S10 from 494 S8 assignments: '+', '.join(x['method_family']+' '+x['accepted_count'] for x in families))
