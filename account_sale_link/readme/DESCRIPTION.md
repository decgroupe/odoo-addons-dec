Display related sale orders directly on the invoice form.

- Computes and shows the sale orders referenced by an invoice via the `invoice_origin`
  field and exposes a quick action to open related sale orders.

## Technical details

`account.move` is extended with a computed One2many `sale_order_ids` and an integer
`sale_order_count` computed from `invoice_origin`. The implementation supports
comma-separated origins and provides `action_view_sale_order()` which opens the related
orders and clears the `context` to avoid default filters.
