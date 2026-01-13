Add contextual sales information to assignment and notification emails.

- When a salesperson is assigned to a sale order, the notification email includes extra
  details: linked opportunity, delivery address, shipping ZIP, and the order total
  amount.
- Keeps recipients informed without needing to open Odoo.

## Technical details

**sale.order**

Overrides `_get_assigned_extra_values()` to return sale-specific field values. The
method collects `opportunity_id`, `partner_shipping_id`, `partner_shipping_zip_id` and
`amount_total` (with currency) from the order and formats them via
`_get_assigned_extra_field_value()` for inclusion in assignment and activity
notification emails.
