Round timesheet timestamps to the nearest quarter hour by default.

- When creating analytic timesheet lines, the default `date_time` is rounded to the
  previous quarter-hour slot (e.g. 14:07 -> 14:00, 14:16 -> 14:15).

## Technical details

The module extends `account.analytic.line` by adding a `date_time` field with a default
computed by `_default_date_time()` which rounds the current datetime to the nearest
15-minute boundary (floor rounding). The helper uses a small `ceil_dt` utility to
compute the rounded value.
