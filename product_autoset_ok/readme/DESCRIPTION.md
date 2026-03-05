Automatically set the product flags `sale_ok` and `purchase_ok` based on
whether the product has been used in sale or purchase orders.

- `sale_ok`: set to True when the product appears in any sale order line.
- `purchase_ok`: set to True when the product appears in any purchase order
	line.
- The operation is scheduled (see Technical details) and can also be run
	manually by calling `product.template.autoset_ok()`.

## Technical details

This module extends `product.template` and provides the following methods:

- `autoset_ok()` — entry point that calls the two helper methods below.
- `_autoset_sale_ok()` — uses `sale.order.line` `_read_group` to collect
	products that currently have `sale_ok = False` but appear on sale lines,
	then writes `sale_ok = True` on their templates.
- `_autoset_purchase_ok()` — same approach using `purchase.order.line`
	to set `purchase_ok = True`.

Products are updated by writing the boolean flags on the related
`product.template` records. The module also installs a cron job
(`data/ir_cron.xml`) named `ir_cron_product_autoset_ok` that runs
`model.autoset_ok()` every hour.

Tests are provided in `tests/test_product_template.py` and verify:

- flags are set only for products used in corresponding order lines;
- archived templates are handled (the code disables `active_test` when
	necessary);
- no changes occur when there are no matching order lines.

See `models/product_template.py` and `data/ir_cron.xml` for implementation
details.
