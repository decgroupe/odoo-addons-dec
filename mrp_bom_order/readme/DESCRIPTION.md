Overrides the default BoM selection order and notifies manufacturing
orders when a newer Bill of Materials exists for the selected product.

- When multiple BoMs match a product, prefer the one ordered by
	`sequence` (descending) and `product_id` using a custom search order.
- Adds a computed `Newer BoM` field on manufacturing orders that points
	to a more recent BoM when one exists.

## Technical details

**Model changes**

- `mrp.bom` (`models/mrp_bom.py`): sets `_order = "code asc, sequence desc"` and
	overrides `_bom_find` to inject a context flag (`mrp_bom_order_override_search_order`) so
	the internal search call uses the module's preferred ordering. The `search`
	method reads that context flag and replaces the hard-coded order with
	`sequence desc, product_id` when present.

- `mrp.production` (`models/mrp_production.py`): adds the computed field
	`newer_bom_id` (Many2one to `mrp.bom`) computed by `_compute_newer_bom_id`.
	The compute calls `mrp.bom`'s `_bom_find` and sets `newer_bom_id` when the
	BOM selected by `_bom_find` differs from the MO's `bom_id`.

**Tests**

- The module includes tests (`tests/test_mrp_bom_order.py`) that verify the
	`newer_bom_id` computation across different `sequence` and `code` values.

**Caveats**

- The module overrides the search order only when `_bom_find` is executed
	(via the injected context flag). It intentionally avoids globally changing
	search behaviour outside the BoM selection flow.

