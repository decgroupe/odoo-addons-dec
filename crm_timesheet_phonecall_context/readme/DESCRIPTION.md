Ensure phonecalls are created with the correct project context.

- When creating a phonecall from a timesheet/analytic line, the available
	phonecall selection is filtered to the current `project_id` so the default
	project is not lost.

## Technical details

**Model changes**

- Adds a `phonecall_id` Many2one on `account.analytic.line` with a computed
	binary domain field `phonecall_id_domain`. The domain limits selectable
	phonecalls to those matching the current `project_id`.

**View changes**

- Inherits the `account.analytic.line` form view and inserts the
	`phonecall_id` field next to `lead_id`. The field is rendered with a
	context that sets `default_project_id` to the current `project_id`,
	and `default_description` to the analytic line `name`, ensuring new
	phonecalls are created with the correct default values.

**Implementation**

- Computation is implemented in `_compute_phonecall_id_domain`, which sets
	the domain to `[("project_id", "=", rec.project_id.id)]` when a
	`project_id` is present. The dynamic domain uses a `Binary` computed field
	as required by Odoo 18.0 patterns for dynamic domains.

No new models or database schema changes are introduced; the module is a UX
improvement to keep project context when creating phonecalls from timesheets.
