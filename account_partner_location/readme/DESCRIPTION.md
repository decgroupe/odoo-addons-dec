Expose partner ZIP and city on invoices and invoice lines for filtering and reporting.

- Adds stored related fields `partner_zip_id` and `partner_city_id` to both
  `account.move` and `account.move.line`, sourced from the partner, enabling grouping
  and filtering of accounting entries by location.

## Technical details

**account.move and account.move.line**

Both models get two stored related fields: `partner_zip_id` (Many2one to `res.city.zip`
via `partner_id.zip_id`) and `partner_city_id` (Many2one to `res.city` via
`partner_id.city_id`).

**View inheritance**

The invoice tree view includes the partner ZIP as an optional hidden column. The search
view adds group-by filters for partner and ZIP location.
