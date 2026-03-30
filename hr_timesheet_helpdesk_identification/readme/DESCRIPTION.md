Show identification information from a linked Helpdesk ticket on timesheets.

- When an analytic timesheet line is linked to a helpdesk ticket, the module computes a
  human-readable identification string from the ticket and displays it next to the
  `ticket_id` field on the timesheet form.

## Technical details

The module extends `account.analytic.line` and adds a computed field
`ticket_identification`:

- `ticket_identification` (Char, compute) is computed in
  `_compute_ticket_identification` which calls `ticket_id._get_name_identifications()`
  on the linked helpdesk ticket and joins the returned fragments with `/`.

The field is injected in the timesheet form by inheriting the view
`helpdesk_timesheet_ticket_context.hr_timesheet_line_form_view` and adding the
`ticket_identification` field immediately after `ticket_id`. The field is hidden when no
`ticket_id` is set (`invisible="not ticket_id").

No persistent data is stored on the ticket beyond the existing relations;
`ticket_identification` is purely a computed, read-only aid for users.
