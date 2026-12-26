CREATE TABLE subscriptions (
  month TEXT NOT NULL,
  customer_id TEXT NOT NULL,
  segment TEXT NOT NULL CHECK(segment IN ('SMB','Mid-market','Enterprise')),
  mrr INTEGER NOT NULL CHECK(mrr>0),
  PRIMARY KEY(month,customer_id)
);
