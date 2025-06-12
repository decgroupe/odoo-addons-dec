Provide shortcuts to open standard Purchase views from purchase records.

- Adds helper methods to open the purchase form or a filtered list of purchase orders
  depending on the current recordset.

## Technical details

`purchase.order` is extended with:

- `action_view_base()` which fetches the base action defined by
  `purchase.purchase_form_action`.
- `action_view()` adapts that action for the current `purchase.order` recordset: when
  multiple IDs are present a domain is applied; for a single record the action is
  adjusted to show the form view and `res_id` is set.

This keeps the original purchase actions while providing convenient shortcuts to open
them in the current browsing context.
