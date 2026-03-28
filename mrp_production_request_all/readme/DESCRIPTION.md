Create one manufacturing order per pending unit from a production request.

- Adds a "Create all Manufacturing Orders" button on the approved production request
  form that generates one MO of quantity 1 for each pending unit.
- Saves time when a request for multiple units needs to be fulfilled as individual
  tracked productions instead of a single large MO.

## Technical details

**mrp.production.request**

Adds the `create_all_manufacturing_orders()` method which loops over the remaining
`pending_qty` and, for each unit, instantiates the standard
`mrp.production.request.create.mo` wizard with `mo_qty = 1` and calls `create_mo()`.

**View inheritance**

The form view adds a highlighted button before the "Done" button, visible only to
production request managers when the request is approved and has pending quantity.
