Display supply progress and picking origins for MRP records.

- Adds visual indicators and computed values that show how far a production is from
  being fully supplied by related pickings and whether the picking lines originated from
  expected sources.

## Technical details

The addon computes helper fields (eg. `supply_progress`) on
`mrp.production`/`stock.move` and exposes methods to retrieve the originating picking
references and their state. These fields are used in list/form views to quickly assess
supply status.
