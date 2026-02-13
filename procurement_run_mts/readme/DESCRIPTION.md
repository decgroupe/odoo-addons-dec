Extend the procurement scheduler to detect and handle confirmed make-to-stock moves
lacking orderpoints.

- The scheduler checks confirmed MTS moves (in pickings or production raw moves) where
  the product has no reordering rules and raises a clear `UserError` when such products
  cannot be reordered automatically.

## Technical details

The addon extends `procurement.group` and adds `_try_mts_moves_without_orderpoint` which
locates MTS moves eligible for reorder checks using helper filters
(`_filter_mts_picking_moves_to_reorder`, `_filter_mts_production_moves_to_reorder`). For
each affected product it calls `_action_cannot_reorder_product` which raises a
`UserError` with a helpful message. The scheduler run integrates this check before the
base scheduler tasks and preserves multi-company and cursor behavior.
