This module adds an extra access-control layer for sensitive manufacturing
changes.

- It introduces a dedicated Manufacturing Super-Manager group.
- It restricts edition of the Bill of Materials code to authorized users.
- It provides a controlled bypass context for trusted automated flows.

## Technical details

**Dedicated security group**

The module defines `mrp_acl.group_mrp_supermanager`, implied from the standard
MRP manager group, with root and admin users included by default.

**BoM code protection**

The model `mrp.bom` overrides `write()` and intercepts updates on the `code`
field. If the current user is not superuser, not in the super-manager group,
and no bypass context is set, it raises an `AccessError`.

**Shared error builder**

The model `mrp.production` provides helper methods used to build a detailed
error message listing the eligible super-managers to contact.

**Bypass context**

Setting `bypass_supermanager_check=True` in context skips this custom ACL check
and falls back to standard Odoo access rights.
