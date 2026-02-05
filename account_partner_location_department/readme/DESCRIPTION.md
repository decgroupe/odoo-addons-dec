Add partner state and department information to invoices and
accounting lines for more granular reporting.

- Extends `account.move` and `account.move.line` to include partner's
	state and department fields so invoices and entries can be filtered
	or grouped by these organizational attributes.

## Technical details

The addon adds `partner_state_id` and `partner_department_id` fields to
invoices and mirrors them on invoice lines where appropriate. Values
are filled from the linked partner on invoice creation and can be used
in reports and account view filters.
