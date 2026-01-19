This module prevents manufacturing with invalid Bill of Materials (BoM)
components by raising clear warnings when a BoM line references an archived
or obsolete product. It also prevents creating production moves with a zero
quantity when associated to a manufacturing order.

- Prevents manufacturing when any BoM component is archived.
- Prevents manufacturing when any BoM component is in state "obsolete".
- Blocks creating/updating production move lines to a zero produced quantity.

## Technical details

The module extends the manufacturing and stock move logic:

**`mrp.production`**

- Overrides `create` and `write` to call `_check_bom_warnings()` when the
	BoM or state is set/changed. The check iterates BoM lines and raises a
	`UserError` with a human-friendly list of problems when a component is
	archived (`active == False`) or has `state == 'obsolete'`.

**`stock.move`**

- Overrides `write` to forbid setting `product_uom_qty` to a value <= 0 on
	moves linked to a production (`production_id`), raising a `UserError`.

See `models/mrp_production.py` and `models/stock_move.py` for implementation
details and the unit tests in `tests/test_mrp_warnings.py`.
