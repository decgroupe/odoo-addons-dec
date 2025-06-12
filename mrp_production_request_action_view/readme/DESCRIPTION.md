Open production request records in list or form view from any context.

- Provides a reusable `action_view()` method on `mrp.production.request` that returns an
  action window to display one or more requests in the appropriate view mode (form for a
  single record, list for multiple).

## Technical details

**mrp.production.request**

Adds `action_view_base()` which loads the standard production request action from XML ID
`mrp_production_request.mrp_production_request_action`.

Adds `action_view()` which adapts the base action: for a single record it opens the form
view with the record pre-loaded; for multiple records it sets a domain filter on the
list view.
