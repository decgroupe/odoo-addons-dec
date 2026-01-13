This module enriches project task assignment notifications with sales context.

- It adds useful business details to emails when a task is assigned.
- It helps assignees identify the related sale item and delivery context quickly.
- It improves readability of both direct assignment and activity assignment
	notifications.

## Technical details

**Task notification enrichment**

The module extends `project.task` and overrides
`_get_assigned_extra_values(assigned_type)` to inject additional values used by
`mail_extra_notify`.

**Injected fields**

When a task is linked to a sale line, it contributes the sale order line
(`sale_line_id`) and shipping partner (`partner_shipping_id` from the related
sale order). It also always includes the shipping ZIP
(`partner_shipping_zip_id`).

**Notification template hook**

A dedicated template override for `project.project_message_user_assigned`
ensures the project assignment email flow renders through the shared
`mail_qweb.message_user_assigned` template, so these extra values appear
consistently.
