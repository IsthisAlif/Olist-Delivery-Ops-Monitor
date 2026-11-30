# AI Workflow Log

## Entry 1: Top states query
- **Asked:** how to count orders per state
- **Got:** a GROUP BY query with a JOIN
- **Verified:** compared total across all states to the 99,441 orders in raw_orders

## Entry 2: Load verification
- **Checked:** column types and order status counts after loading
- **Found:** timestamps loaded correctly; status counts sum to 99,441
- **Decision:** exclude non-delivered orders from delivery-time metrics

## Entry 3: SQL view layer
- **Built:** 4 views (orders_clean, items_agg, reviews_agg, order_summary)
- **Risk:** joining orders to items directly would duplicate rows and inflate revenue
- **Fix:** aggregated child tables to order level first
- **Verified:** view has 99,441 unique orders; view revenue = raw revenue

## Entry 4: Quality checks
- **Built:** a SQL view that runs 9 checks (reconciliation, integrity, anomalies)
- **Found:** ___ (fill in your real findings)
- **Decision:** flagged bad rows instead of deleting them, so the raw data stays untouched