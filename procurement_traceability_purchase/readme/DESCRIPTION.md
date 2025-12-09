Link purchase orders and purchase lines to procurement groups and provide convenient
actions to view them.

- Adds relations from `procurement.group` to `purchase.order` and `purchase.order.line`
  and exposes counters and actions to navigate to the related records.

## Technical details

The module extends `procurement.group` with the following:

- `purchase_order_ids` (One2many to `purchase.order`, inverse `group_id`) and
  `purchase_order_count` (computed count).
- `purchase_order_line_ids` (One2many to `purchase.order.line`, inverse
  `procurement_group_id`) and `purchase_order_line_count` (computed count).
- `action_view_purchase_orders()` and `action_view_purchase_order_lines()` return
  actions that open purchase orders or purchase order lines filtered to the current
  procurement group and with an empty `context` to avoid side-effects.

This provides traceability from procurements to the generated purchase documents and
quick navigation in the UI.
