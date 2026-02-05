This module provides the base layer for sale document traceability.

- It adds a dedicated traceability area in the sale order line form.
- It exposes a compact visual status marker for sale orders.
- It standardizes traceability labels that other modules can reuse.

## Technical details

**Sale order traceability metadata**

The module extends sale.order with a computed state_symbol field and a
get_head_desc() helper that returns a normalized header and description based
on the order state.

**Sale order line bridge**

The module extends sale.order.line with get_head_desc() and delegates to the
parent order, so line-level traceability uses the same metadata.

**View extension hook**

The inherited sale order form view injects a dedicated traceability container
in the order line form. This acts as a stable insertion point for downstream
modules that display linked documents.
