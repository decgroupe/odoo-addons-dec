Show identification data from a linked CRM lead/opportunity on timesheets.

- When an analytic timesheet line is linked to a CRM lead (`lead_id`),
  compute a human-readable identification string and display it on the
  timesheet form to improve traceability.

## Technical details

The module adds a computed `lead_identification` (Char) field on
`account.analytic.line` computed by `_compute_lead_identification` which
calls `lead_id._get_name_identifications()` and joins the returned
fragments with ` / `.
