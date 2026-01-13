Add contextual CRM information to assignment and notification emails.

- When a salesperson is assigned to a lead or opportunity, the notification email
  includes extra details: customer name, delivery address, email, expected revenue (with
  probability), creation date, and deadline.
- Keeps recipients informed without needing to open Odoo.

## Technical details

**crm.lead**

Overrides `_get_assigned_extra_values()` to return CRM-specific field values. The method
collects `create_date`, `partner_id`, `partner_shipping_id`, `email_from`,
`expected_revenue`, `probability` and `date_deadline` from the lead and formats them via
`_get_assigned_extra_field_value()` for inclusion in assignment and activity
notification emails.
