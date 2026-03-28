This module displays project task links directly on sale order lines.

- It shows tasks related to each sale order line in the traceability area.
- It helps sales users quickly understand project execution linked to sold services.
- It keeps sales and project follow-up connected from a single form view.

## Technical details

**Model extension**

The module extends `sale.order.line` with a `task_ids` One2many field pointing to
`project.task` through `sale_line_id`.

**View integration**

It inherits the sale traceability form view and injects a dedicated `task_ids` block
into the existing `traceability_container` on sale order lines.

**Visibility and access**

The tasks block is hidden for display-only lines and when no task is linked, and it is
restricted to users in `sale_project_traceability.group_sale_project_traceability`.
