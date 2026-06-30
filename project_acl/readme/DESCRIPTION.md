This module adds an extra security layer to project creation.

- It introduces a dedicated Super-Manager group for projects.
- When enabled, only users in this group can create new projects.
- It can be toggled on or off through a system parameter, so existing
  workflows are not impacted by default.

## Technical details

**Dedicated security group**

The module defines `project_acl.group_project_supermanager`, implied from the
standard project manager group. Root and admin users are included by default.

**Create access control hook**

The model `project.project` overrides `create()` and blocks creation with an
`AccessError` when the super-manager check is enabled and the current user is
not in the Super-Manager group.

**Activation flag**

The check is controlled by `ir.config_parameter`
`project_acl.supermanager_check_enabled` (default: `False`).

**Bypass context for controlled flows**

The context key `bypass_supermanager_check=True` can be used by trusted flows
to skip this custom check and keep relying on standard Odoo ACL rules.
