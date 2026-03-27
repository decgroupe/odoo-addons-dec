This module prevents automatic execution of orderpoints for products that are explicitly
configured as `make_to_stock` (i.e. producible but kept in stock), so procurement rules
do not create unnecessary replenishment orders.

- Stops scheduler-driven orderpoint runs from creating procurements for `make_to_stock`
  products.
- Keeps normal procurement behaviour for other product routes.

## Technical details

The module customizes stock rule processing to skip orderpoint executions when the
related product is configured with the `make_to_stock` route.

Implementation notes:

- Adds logic in the stock rule processing (`stock.rule` related code) to detect products
  with the `make_to_stock` configuration and ignore them during automated orderpoint
  runs.
- Unit tests under `tests/test_stock_orderpoint_ignore.py` verify that orderpoints for
  `make_to_stock` products are not executed while other products continue to be
  processed normally.

This prevents generating unnecessary procurement moves for products that are managed as
stocked items even if they are producible.
