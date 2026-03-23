This module propagates the `project_id` from a Sale Order to Manufacturing Orders
created from a Manufacturing Request.

- When a manufacturing order is created from a manufacturing request linked to a sale
  order, the sale order's project is assigned to the created MO.
- If the sale order has no project, the manufacturing order remains without a project.
- The project is not stored on the manufacturing request itself; it is used only when
  preparing the MO values.

## Technical details

**Propagation**

The module inherits the transient wizard `mrp.production.request.create.mo` and
overrides `_prepare_manufacturing_order` to inject the project's id in the values used
to create the manufacturing order:

- If `mrp.production.request.sale_order_id` is set, `vals['project_id']` is set to
  `request.sale_order_id.project_id.id` before creating the MO.

**No persistent change on requests**

No new fields are added to `mrp.production.request`. The project is not persisted on the
request record; it is read from the linked sale order at creation time and forwarded to
the created `mrp.production` record.

**Tests**

The module includes tests that verify the propagation and the edge cases
(`tests/test_mrp_production_request_project.py`). They assert that:

- the MO receives the `project_id` when the request is linked to a sale order carrying a
  project;
- no project is set on the MO when the request has no sale order or when the sale order
  has no project.
