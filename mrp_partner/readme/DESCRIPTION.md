Link a manufacturing order to a partner and expose partner fields in MRP views.

- Adds an optional `partner_id` on manufacturing orders so a production can be
  associated with a contact (useful when linked to a specific supplier or customer).
- Automatically resolves and stores the `commercial_partner_id` for reporting, kanban
  display and filtering.
- Supports grouping and searching production orders by partner across tree, form, search
  and kanban views.

## Technical details

**mrp.production**

Adds two fields: `partner_id` (a Many2one to `res.partner`) and `commercial_partner_id`
(a stored, readonly related field computed from `partner_id.commercial_partner_id`,
using `compute_sudo`).

**View inheritance**

The module injects the partner field into the MRP production tree, form, search and
kanban views. The kanban view (from `mrp_stage`) displays the commercial partner with a
truck icon, making supplier/customer info visible on production order cards.
