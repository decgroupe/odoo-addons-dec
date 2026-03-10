Display a special header for small-supply consumable products on stock moves.

- When a product is marked as `small_supply` and is a consumable (`type = 'consu'`) and
  storable, the stock move pre-header is replaced with a fuel/consumable icon and the
  translated field label.

## Technical details

The addon extends `stock.move` and overrides `_get_pre_header()` to return a custom head
string for `product.product` records having the `small_supply` flag. It queries
`ir.model.fields` to obtain the translated field label and prefixes it with an emoji
(⛽). For other moves the base implementation is used.
