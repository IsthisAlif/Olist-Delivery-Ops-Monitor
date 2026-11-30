# Findings for the Operations Manager

Data: Olist orders, Sep 2016 to Oct 2018. Delivery metrics use delivered orders only
(96,470 orders). "Late" means delivered after the estimated date.

## 1. Late deliveries spiked in two periods
- Nov 2017: 12.4% late (vs 4.2% in Oct), coinciding with order volume rising
  from 4,478 to 7,288 (about +63%).
- Feb-Mar 2018: 14.1% and 19.0% late, the worst stretch in the data.
- From Apr 2018 the late rate fell back to 1-7%.
- **Recommendation:** Review carrier capacity ahead of peak months such as
  November. Investigate Feb-Mar 2018 with carrier and seller data, since this
  dataset shows when lateness happened but not why.

## 2. Late deliveries are linked to much lower customer satisfaction
- Late orders average 2.27 / 5 versus 4.29 / 5 for on-time orders.
- Although only 6.8% of orders are late, each one carries a large satisfaction penalty.
- **Recommendation:** Treat late delivery as a customer satisfaction risk.
  Consider proactive delay notifications and track the late rate monthly
  against a target.

## 3. Lateness is concentrated in certain states and sellers
- Highest % late: Alagoas (AL) at 21.4%, followed by Maranhao (MA) at 17.4%
  and Sergipe (SE) at 15.2%. All are in Brazil's North/Northeast, versus
  6.8% overall.
- All 10 of the slowest sellers (50+ delivered orders) have an average review
  score below 4.0; the worst has 30.1% late and a 3.00 score.
- One seller in MA with 389 delivered orders has a 19.0% late rate, which
  makes it a high-impact case.
- **Recommendation:** Review delivery estimates for the Northeast states, for
  example by padding promised dates. Contact the slowest high-volume sellers
  about their shipping times.

## Limitations
- Reviews are linked to orders, not just delivery. Late orders may also have
  other problems, so the data shows an association, not proof that lateness
  alone causes low scores.
- Sep-Oct 2018 are partial months and are excluded from the default view.