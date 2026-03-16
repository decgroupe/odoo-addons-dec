Track partner 'academy' information on CRM leads and partners.

- Adds a field to associate a lead/partner with an academy or training organisation so
  sales/marketing can segment and report on academy-related opportunities.

## Technical details

The module adds a `partner_academy_id` Many2one to `crm.lead` and possibly to
`res.partner` with related view and search filters. It includes helpers to copy the
partner's academy onto newly created leads and to filter views by academy.
