Provide shortcuts to open standard Manufacturing views from MRPs.

- Adds helper methods on `mrp.production` to open the production form, or a filtered
  list when multiple records are selected. Also provides a convenient
  `action_open_product` to open the related product.

## Technical details

`mrp.production` is extended with:

- `action_view_base()` fetching the base action `mrp.mrp_production_action`.
- `action_view()` adapting this action to the current recordset (domain for multiple
  records, form + `res_id` for a single record).
- `action_open_product()` delegates to the related product's `action_view` and clears
  the `context` to avoid side-effects.
