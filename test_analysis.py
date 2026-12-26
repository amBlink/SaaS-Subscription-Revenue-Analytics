import unittest
import sqlite3
from analysis import generate, metrics, SEGMENTS, ROOT
class TestRevenue(unittest.TestCase):
    def test_monthly_bridge(self):
        rows=generate()
        for name in ['All']+SEGMENTS:
            for r in metrics(rows,name):
                self.assertEqual(r['start_mrr']+r['new_mrr']+r['reactivation_mrr']+r['expansion_mrr']-r['contraction_mrr']-r['churn_mrr'], r['end_mrr'])
                self.assertEqual(r['arr'],12*r['end_mrr'])
    def test_sql_matches_python(self):
        rows=generate()
        db=sqlite3.connect(':memory:')
        db.executescript((ROOT/'sql/schema.sql').read_text())
        db.executemany('INSERT INTO subscriptions VALUES (:month,:customer_id,:segment,:mrr)',rows)
        q=db.execute((ROOT/'sql/revenue_movements.sql').read_text()).fetchall()
        keys=['month','start_mrr','end_mrr','new_mrr','reactivation_mrr','expansion_mrr','contraction_mrr','churn_mrr']
        self.assertEqual(q,[tuple(r[k] for k in keys) for r in metrics(rows)[1:]])
        db.close()
    def test_segments(self):
        rows=generate()
        self.assertEqual(len({(r['month'],r['customer_id']) for r in rows}),len(rows))
        self.assertEqual(sum(metrics(rows,s)[-1]['end_mrr'] for s in SEGMENTS),metrics(rows)[-1]['end_mrr'])
if __name__=='__main__': unittest.main()
