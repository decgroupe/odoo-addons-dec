Propagate Sale Order information to Manufacturing Orders and set the partner from
shipping details.

- When MOs are created from sales or related stock moves, the module attempts to set
  `sale_order_id` on `mrp.production` (using `sale_line_id` or move origins) and sets
  the MO `partner_id` to the sale order's `partner_shipping_id` when available.

## Technical details

`mrp.production` is extended with a `sale_order_id` Many2one. The `create` method is
adapted to recover the sale order from `sale_line_id` or from related stock moves and
set the production's `partner_id` from the sale shipping address. This preserves
behavior also implemented by `sale_mrp_link` (was OCA and is now part of this repository
since 18.0) when present.
