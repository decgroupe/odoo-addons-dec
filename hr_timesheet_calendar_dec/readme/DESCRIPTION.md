Provides calendar views and display helpers for timesheet lines.

- Calendar-friendly timesheet view: adds dedicated calendar views to display timesheet
  lines with start, duration and coloring by project or user.
- Hides duplicate names: when a timesheet's `name` equals the linked task name, the
  displayed title is replaced to keep calendar events readable.
- Quick-create integration: uses the `hr_timesheet_autofill` quick-create form so users
  can add lines directly from the calendar.

## Technical details

- Adds two calendar views to present timesheet lines with start/duration and coloring by
  project or user, with quick-create support from the timesheet autofill addon.
- Extends `account.analytic.line` with `same_task_name` (Boolean) and `calendar_name`
  (Char); a compute method clears `calendar_name` when the task name equals the line
  name to avoid duplicate titles in calendar widgets.
- Depends on the calendar and related timesheet addons declared in the manifest and
  integrates with the quick-create form for fast entry.
- Note: calendar views do not reliably support `attrs` invisibility, so the module uses
  `calendar_name` as a pragmatic workaround.
