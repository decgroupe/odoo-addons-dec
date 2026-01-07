Use purchase pricelist rules when creating procurements/purchase lines.

- When a procurement creates a purchase order, update the generated purchase line's
  `price_unit` using the destination purchase order's pricelist so the PO reflects
  correct prices for the supplier and quantity.
- Prevent procurement stock rules from overwriting the pricelist-calculated price
  when updating existing purchase order lines.

## Technical details

**purchase.order.line**

Overrides `_prepare_purchase_order_line()` which is called when
creating a PO from a procurement. If the purchase order has a pricelist, the module
computes the appropriate price via `_get_price_unit()` taking into account taxes and
updates `res['price_unit']`.

**stock.rule**

Overrides `_update_purchase_order_line()` to protect the pricelist-calculated
`price_unit` from being overwritten by procurement stock rule logic. If the purchase
order has a pricelist and a price is already set on the line, the value is removed
from the update values so the pricelist price is preserved.
