import csv
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]
r=list(csv.DictReader((root/'data/Data_S8_494_Intervention_Evidence.csv').open(encoding='utf-8-sig')))
s=list(csv.DictReader((root/'data/Data_S10_Intervention_Frequency.csv').open(encoding='utf-8-sig')))
assert len(r)==494
for entry in s:
    k=entry['final_tier_column']; n=Counter(x[k] for x in r)
    assert (n['strict'],n['scoped'],n['strict']+n['scoped'])==(int(entry['strict_count']),int(entry['scope_qualified_count']),int(entry['accepted_count'])), entry
assert r[12]['cross_fidelity_tier']=='scoped'
assert r[280]['acquisition_tier']=='scoped' and 'test' in r[280]['target_label_selection_protocol']
x=list(csv.DictReader((root/'data/Data_S11_Illustrative_Within_Study_OOD_Contrasts.csv').open(encoding='utf-8-sig')))
assert len(x)==7 and sum(bool(e['MAE_reduction_percent']) for e in x)==5
print('PASS: 494 rows, six reconciled tier columns, 7 OOD contrasts')
