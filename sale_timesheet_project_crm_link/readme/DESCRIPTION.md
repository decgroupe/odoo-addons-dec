Link projects created from sale orders back to the originating CRM opportunity so
projects and their tasks clearly trace to the originating sale.

- When a sale order includes an opportunity (CRM lead), the project created by the sale
  is linked to that opportunity. This improves traceability between CRM, sales and
  project work.

## Technical details

The module customises sale order project creation by overriding
`_get_create_project_data()` on `sale.order` to inject a `linked_lead_id` key in the
dictionary used to create projects. The override calls the super implementation then
updates the returned mapping with:

- `linked_lead_id`: the value of `sale.order.opportunity_id` (or `False` when no
  opportunity is set).

Because `action_create_project()` uses `_get_create_project_data()` for the project
creation payload, the created `project.project` receives the `linked_lead_id` value when
applicable.

**Files to inspect**

- `models/sale_order.py` — implements the `_get_create_project_data` override.
- `tests/test_sale_timesheet_project_crm_link.py` — unit tests that verify the
  `linked_lead_id` is present in the payload and that projects created from sale orders
  inherit the opportunity link.

**Caveats**

- This module only ensures the opportunity link is passed to created projects. It does
  not add fields to timesheets directly; linking timesheets to sale orders/opportunities
  may be handled by other modules (for example `sale_timesheet`).
