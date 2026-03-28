Add a stored computed flag to mark products as manufacturable.

- Introduces a stored boolean `manufacturable` to avoid repeatedly scanning BoMs to
  determine whether a product can be manufactured.

## Technical details

The module extends `product.product` with a stored computed field:

- `manufacturable` (Boolean, compute, store) is computed in `_compute_manufacturable`
  and becomes True when the product has at least one active Bill of Materials of type
  `normal`.

The computation depends on related `bom_ids` fields and is optimized to perform a
focused search for products that actually have BoMs, leaving other products as False.
