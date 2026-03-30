Expose project identification data on timesheet lines for easy search and reporting.

- Adds a computed `project_identification` field to timesheet entries so the linked
  project's code and short name are visible directly on the line.
- Enables grouping, filtering and searching timesheets by project identifier without
  opening each record.

## Technical details

**account.analytic.line**

Adds a `project_identification` Char field computed via
`_compute_project_identification()`. The method reads the project's identification
string by calling `_get_name_identifications()` on the related `project_id` and joins
the results.

**View inheritance**

The timesheet form view displays the `project_identification` field without a label
above the project field group.
