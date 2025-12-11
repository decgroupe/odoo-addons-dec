Show related purchase orders on invoices and provide quick navigation.

- Adds an smart button on vendor bills that displays the number of linked purchase
  orders and opens them on click.
- Computes the link by matching the invoice origin with purchase order names.

## Technical details

**account.move**

Adds two computed fields: `purchase_order_ids` (One2many) and `purchase_order_count`
(Integer). `_compute_purchase_order()` searches for purchase orders whose `name` matches
the `invoice_origin` field of the invoice (split by spaces).

Provides `action_view_purchase_order()` which delegates to the purchase order's
`action_view()` method to display linked records.

**View inheritance**

The vendor bill form view adds a stat button in the button box showing the linked
purchase orders count with a shopping cart icon.
