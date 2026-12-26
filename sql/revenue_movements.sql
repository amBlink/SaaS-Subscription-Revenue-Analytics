-- Consecutive-month revenue movements; July is the opening observation.
WITH months AS (SELECT DISTINCT month FROM subscriptions),
pairs AS (
 SELECT month, strftime('%Y-%m',date(month||'-01','-1 month')) AS previous
 FROM months WHERE month > (SELECT MIN(month) FROM months)
),
ids AS (
 SELECT p.month,p.previous,s.customer_id FROM pairs p
 JOIN subscriptions s ON s.month IN (p.month,p.previous)
 GROUP BY p.month,p.previous,s.customer_id
),
changes AS (
 SELECT i.month,i.customer_id,COALESCE(a.mrr,0) AS old_mrr,
 COALESCE(b.mrr,0) AS new_mrr,
 EXISTS(SELECT 1 FROM subscriptions h WHERE h.customer_id=i.customer_id AND h.month<i.month) AS seen_before
 FROM ids i
 LEFT JOIN subscriptions a ON a.month=i.previous AND a.customer_id=i.customer_id
 LEFT JOIN subscriptions b ON b.month=i.month AND b.customer_id=i.customer_id
)
SELECT month,SUM(old_mrr) AS opening_mrr,SUM(new_mrr) AS ending_mrr,
 SUM(CASE WHEN old_mrr=0 AND seen_before=0 THEN new_mrr ELSE 0 END) AS new_mrr,
 SUM(CASE WHEN old_mrr=0 AND seen_before=1 THEN new_mrr ELSE 0 END) AS reactivation_mrr,
 SUM(CASE WHEN old_mrr>0 AND new_mrr>old_mrr THEN new_mrr-old_mrr ELSE 0 END) AS expansion_mrr,
 SUM(CASE WHEN new_mrr>0 AND new_mrr<old_mrr THEN old_mrr-new_mrr ELSE 0 END) AS contraction_mrr,
 SUM(CASE WHEN new_mrr=0 THEN old_mrr ELSE 0 END) AS churn_mrr
FROM changes GROUP BY month ORDER BY month;
