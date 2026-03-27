Compute and display the full hierarchical category name for document pages.

- Adds a stored `complete_name` for category pages and uses it as the record's display
  name so the UI shows the full path (e.g. "Parent / Child").

## Technical details

The module extends `document.page` and adds:

- `parent_path` (Char, indexed) and `complete_name` (Char, compute, store, recursive) to
  hold the hierarchical path for categories.
- `_compute_complete_name()` computes `complete_name` by joining the parent's
  `complete_name` and the current `name` for `type == 'category'`.
- `_compute_display_name()` is overridden so that `display_name` uses `complete_name`,
  improving readability in lists and breadcrumbs.
