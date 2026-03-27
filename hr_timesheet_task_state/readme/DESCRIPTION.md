Allow setting a task's stage directly from a timesheet line.

- Adds an editable `task_stage_id` field on timesheet lines so that the user can set or
  change the linked task's stage when creating or editing an analytic line.

## Technical details

The module extends `account.analytic.line` with a related (and writable) Many2one field
`task_stage_id` pointing to `project.task.type` via `task_id.stage_id`. Because the
field is related and `readonly=False`, writing to it updates the task's stage directly
from the timesheet record.
