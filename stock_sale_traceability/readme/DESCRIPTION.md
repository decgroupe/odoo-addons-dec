Show sale order information for procurement groups and stock lines.

- When a procurement group is linked to a sale order, use the sale order name as the
  procurement group's description so stock/purchase UIs show the originating sale
  clearly.

## Technical details

`procurement.group` overrides `get_head_desc()` to return the sale order name as the
description when present and different from the group's own name. This improves
traceability between sales and downstream documents like pickings and procurements.
