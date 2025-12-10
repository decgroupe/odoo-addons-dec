This module introduces a "small supply" flag to mark consumable products that are
managed by stock rules.

- `small_supply`: a boolean on `product.template` that allows some storable products to
  be treated as consumables for BOMs and the UI.
- `is_consumable` (computed): a convenience flag exposing whether a product is
  considered consumable according to the module rules.

## Technical details

**Small supply flag and consumable detection**

The addon extends `product.template` with a `small_supply` boolean and a computed
`is_consumable` field. The computation treats a product as consumable when
`type == 'consu'` and either `is_storable` is False, or `is_storable` is True and
`small_supply` is set. The `write` override clears `small_supply` when `is_storable` is
set to False to keep values consistent.

**Views and filters**

The module inherits the product form view to show the `small_supply` field next to
`is_storable` (hidden when `is_storable` is False) and adds a search filter to find
products with `small_supply = True`.

**Tests**

Unit tests exercise the computed behavior and the interaction between `type`,
`is_storable` and `small_supply` to ensure expected consumable logic.
