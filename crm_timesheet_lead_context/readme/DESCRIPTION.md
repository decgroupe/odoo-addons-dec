This module ensures the correct project is selected when creating or
editing timesheet lines linked to CRM leads (opportunities).

- When adding a timesheet line you can select the related opportunity
	and the module provides a dynamic domain so only leads related to the
	current project are shown.
- If the selected project is not related to the chosen lead the project
	is cleared to avoid inconsistent combinations.
- When a project with a linked opportunity is selected, the corresponding
	opportunity is automatically set on the timesheet line.

## Technical details

The module inherits `account.analytic.line` and adds a `lead_id` field
with a computed binary field `lead_id_domain` that provides a dynamic
domain based on `project_id`. Key behaviors implemented in the model:

- `_compute_lead_id_domain`: computes a domain filtering leads by the
	current `project_id` (including related projects).
- `_onchange_lead_id`: unsets `project_id` when it is not among the
	lead's direct or related projects; otherwise defers to the
	superclass onchange to keep existing behavior and avoid overwriting a
	manually selected project.
- `_onchange_project_id`: if the timesheet line has no `lead_id` and the
	chosen project has a `linked_lead_id`, that lead is assigned to the
	line automatically.

The view injects the `lead_id` field after `task_id` and scopes it to
users in the sales team (`sales_team.group_sale_salesman`). The field
context includes `default_project_id` and `default_type: 'opportunity'`
to assist creation flows.

