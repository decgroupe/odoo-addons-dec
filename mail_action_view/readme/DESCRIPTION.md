Open activity records in list or form view from any context.

- Provides a reusable `action_view()` method on `mail.activity` that returns an action
  window to display one or more activities in the appropriate view mode (form for a
  single record, list for multiple).

## Technical details

**mail.activity**

Adds `action_view_base()` which returns a generic action window definition for the
`mail.activity` model with list and form view modes.

Adds `action_view()` which adapts the base action: for a single record it opens the
popup form view with the record pre-loaded; for multiple records it sets a domain filter
on the list view.
