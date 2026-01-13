This module enriches assignment notifications on invoices.

- It adds business context to emails sent when an invoice is assigned.
- It helps recipients understand the document at a glance without opening it.
- It keeps assignment and activity notifications more informative for accounting
	workflows.

## Technical details

**Model extension**

The module extends `account.move` and overrides
`_get_assigned_extra_values(assigned_type)`.

**Injected extra values**

The override contributes invoice metadata used by `mail_extra_notify`, including
origin (`invoice_origin`), delivery address (`partner_shipping_id`, when
available), state (`state`), and total amount (`amount_total`).

**Notification integration**

These extra values are passed through the base notification formatting helpers,
so both user assignment emails and scheduled activity assignment emails include
the additional account-specific context.
