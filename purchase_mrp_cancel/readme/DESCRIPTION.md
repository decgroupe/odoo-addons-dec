Improve move ownership resolution to include manufacturing orders.

- Extends `purchase_stock_cancel` logic to consider `mrp.production` (manufacturing
  orders) as potential owners of stock moves when determining the move's origin or
  owner.

## Technical details

`purchase.order.line` overrides `_get_move_owner(move)` to return the super result or,
if none is found, the move's `raw_material_production_id`. This allows the cancellation
helper to find MOs as owners of moves that originate from manufacturing raw materials.

This module also supports tests that exercise this behavior alongside the
`purchase_stock_cancel` suite.
