Expose the project type on timesheet lines for filtering and grouping.

- Adds a stored related `project_type_id` field to `account.analytic.line` sourced from
  the linked project, enabling filtering and grouping of timesheet entries by project
  category (e.g. internal, consulting, support).

## Technical details

**account.analytic.line**

Adds `project_type_id` as a stored related Many2one to `project.type`, sourced from
`project_id.type_id`. The field is automatically available for search, group-by and
reporting on timesheet lines.
