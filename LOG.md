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

## Entry 5: Streamlit app
- **Built:** 3-tab app reading only from SQL views, with month and state filters
- **Decision:** default to Jan 2017 onward because 2016 months have too few orders to be reliable
- **Verified:** KPI totals with all filters on match the SQL queries in the terminal

## Entry 6: Incomplete months
- **Found:** revenue chart dropped to ~0 in Sep-Oct 2018
- **Cause:** dataset ends mid-Oct 2018, so those months are partial
- **Decision:** default view ends at Aug 2018; users can still widen the range

## Entry 7: Seller ranking view
- **Built:** v_seller_performance using RANK() overall and per state
- **Risk:** sellers with few orders give misleading late %
- **Decision:** minimum-orders slider so rankings aren't driven by tiny samples
- **Verified:** seller view revenue = raw revenue

## Entry 8: Insights
- **Found:** late orders score 2.27 vs 4.29 on-time; AL has 21.4% late
- **Verified:** 6,534 + 89,936 = 96,470 delivered orders, matches earlier checks
- **Caution:** worded findings as associations, not causes

## Entry 9: Deployment
- **Problem:** the DuckDB file and raw CSVs can't go to GitHub
- **Fix:** exported only the three view outputs the app needs to Parquet
- **Verified:** the live app shows the same KPIs as the local one