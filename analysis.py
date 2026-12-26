"""Generate synthetic subscription snapshots and reconcile monthly revenue metrics."""
import csv
import json
import random
import sqlite3
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MONTHS = [f'2026-{i:02}' for i in range(7, 13)]
SEGMENTS = ['SMB', 'Mid-market', 'Enterprise']
PRICES = {'SMB': (49, 79, 109), 'Mid-market': (149, 249, 349), 'Enterprise': (499, 699, 999)}

def generate():
    rng = random.Random(37)
    customers = {}
    rows = []
    counter = 0
    def add():
        nonlocal counter
        counter += 1
        segment = rng.choices(SEGMENTS, [60, 30, 10])[0]
        customers[f'C{counter:04}'] = [segment, rng.choice(PRICES[segment]), True]
    for _ in range(100): add()
    for month in MONTHS:
        if month != MONTHS[0]:
            for customer in customers.values():
                segment, price, active = customer
                if active and rng.random() < {'SMB': .09, 'Mid-market': .06, 'Enterprise': .035}[segment]:
                    customer[2] = False
                elif not active and rng.random() < .10:
                    customer[2] = True
                elif active and rng.random() < .16:
                    customer[1] = rng.choice(PRICES[segment])
            for _ in range(rng.randint(11, 22)): add()
        for cid, (segment, price, active) in sorted(customers.items()):
            if active: rows.append(dict(month=month, customer_id=cid, segment=segment, mrr=price))
    return rows

def metrics(rows, segment='All'):
    bymonth = defaultdict(dict)
    seen = set()
    result = []
    prior = {}
    for r in rows:
        if segment == 'All' or r['segment'] == segment:
            bymonth[r['month']][r['customer_id']] = int(r['mrr'])
    for month in MONTHS:
        now = bymonth[month]
        start = sum(prior.values())
        end = sum(now.values())
        new = sum(v for c,v in now.items() if c not in seen)
        react = sum(v for c,v in now.items() if c in seen and c not in prior)
        lost = sum(v for c,v in prior.items() if c not in now)
        expansion = sum(max(0,v-prior[c]) for c,v in now.items() if c in prior)
        contraction = sum(max(0,prior[c]-v) for c,v in now.items() if c in prior)
        churned = len(prior.keys()-now.keys())
        assert start + new + react + expansion - contraction - lost == end
        result.append(dict(month=month,start_mrr=start,end_mrr=end,arr=end*12,
                           active=len(now),start_customers=len(prior),churned=churned,
                           new_mrr=new,reactivation_mrr=react,expansion_mrr=expansion,
                           contraction_mrr=contraction,churn_mrr=lost,
                           churn_rate=round(100*churned/len(prior),2) if prior else None,
                           nrr=round(100*(start+expansion-contraction-lost)/start,2) if start else None))
        seen.update(now)
        prior = now
    return result

def main():
    rows = generate()
    with (ROOT/'data/subscriptions.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['month','customer_id','segment','mrr'])
        writer.writeheader(); writer.writerows(rows)
    report = {s:metrics(rows,s) for s in ['All']+SEGMENTS}
    db=sqlite3.connect(':memory:')
    db.executescript((ROOT/'sql/schema.sql').read_text())
    db.executemany('INSERT INTO subscriptions VALUES (:month,:customer_id,:segment,:mrr)',rows)
    sql = db.execute((ROOT/'sql/monthly_metrics.sql').read_text()).fetchall()
    assert sql == [(r['month'],r['active'],r['end_mrr']) for r in report['All']]
    db.close()
    (ROOT/'data/metrics.js').write_text('window.REVENUE = '+json.dumps(report,separators=(',',':'))+';\n')
    (ROOT/'data/metrics.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Snapshots:',len(rows))
    for s, values in report.items(): print(s,values[-1])
    return report

if __name__=='__main__': main()
