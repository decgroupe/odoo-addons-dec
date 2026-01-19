Prevent automatic manufacturing from a procurement when the product is
archived, in an incompatible state, or has no Bill of Material (BoM) defined
or the BoM contains no components.

## Technical details

This module inherits `stock.rule` and enforces additional checks before
launching a manufacturing order from a procurement. It overrides
`_run_manufacture` and calls `_check_run_manufacture_warnings`, which collects
per-procurement issues and causes the procurement to fail fast with a
`ProcurementException` containing the warning messages.

Checks performed:
- `_check_product_active`: raises a `UserError` if the product is archived.
- `_check_product_state`: raises a `UserError` if the product's state is not
	`draft` or `sellable` (suggesting the allowed states by name).
- `_check_no_or_empty_product_bom`: verifies a matching BoM exists and that it
	has at least one component; raises a `UserError` otherwise.

By failing procurement early with clear messages, the module helps users
identify and fix product configuration (activity flag, product state, or
BoM setup) before manufacturing orders are created.
