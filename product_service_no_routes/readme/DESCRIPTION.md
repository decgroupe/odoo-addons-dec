Ensure service products have no stock routes: when a product is set as
`service`, any existing `route_ids` are cleared so routing (procurement
and stock rules) is not applied to services.

## Technical details

- Extends `product.template` and clears `route_ids` automatically when
	a product is created or updated with `type='service'` (`models/product_template.py`).
- The `create` method uses `@api.model_create_multi` to handle batch
	creation and calls `unset_route_ids()` for products whose `type` is
	`service`.
- The `write` method also clears routes when `type` is set to
	`service` on existing products.

This behaviour prevents accidental stock routing on service products
and aligns product configuration with the assumption that routes are
only meaningful for storable/consumable products.
