# Data Quality Report

| Check | Result | Action taken |
|---|---|---|
| Delivered but no delivery date | 8 orders | Excluded from delivery metrics via `is_delivered` flag |
| Date present but not delivered | 6 orders | Excluded from delivery metrics |
| Orders with no items | 775 orders | Kept, but noted as having no revenue |
| Orders with multiple reviews | 547 orders | Averaged per order |
| Summary view vs raw: order count and revenue | Match | None needed |