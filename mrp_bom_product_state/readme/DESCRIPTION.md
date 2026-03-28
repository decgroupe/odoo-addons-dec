Record product state on BoM lines to control production behaviour.

- Adds a `product_state` (eg. draft/obsolete/active) field on BoM lines so BoMs can
  adapt behaviour (procurement choices, UI hints) depending on the referenced product's
  state.

## Technical details

The addon extends `mrp.bom` or `mrp.bom.line` to include a stored `product_state` field
(related to `product.product`'s status) and ensures the value is kept in sync via
compute/write rules. Views are updated to display the state for quick inspection.
