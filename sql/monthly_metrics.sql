SELECT month, COUNT(*) AS active_customers, SUM(mrr) AS ending_mrr
FROM subscriptions
GROUP BY month ORDER BY month;
