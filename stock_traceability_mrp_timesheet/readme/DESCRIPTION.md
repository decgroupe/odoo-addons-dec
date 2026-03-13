Enhance manufacturing display with timesheet-driven progress and improved head
descriptions.

- Shows production progress as a percentage computed from related timesheet entries and
  improves the head description/icon for `mrp.production` records.

## Technical details

The module customizes `mrp.production` presentation helpers to include timesheet-based
progress information:

- `get_head_state_code_symbol()` is extended so that when the production `stage_id.code`
  is `progress` the returned state string appends the integer progress percentage (e.g.
  `In Progress 25%`).
- Tests exercise `get_head_desc()` which combines an emoji-prefixed head and a
  descriptive status (e.g. `🚧In Progress 75%`) and validate the progression as
  timesheet `account.analytic.line` entries are added.

This provides a quick visual cue of MO progress in lists and Kanban views driven by
actual timesheet hours recorded on the related project.
