Trace production orders back to procurement groups for precise traceability.

- Adds relationships and helpers so `mrp.production` records can be associated with
  their originating `procurement.group` (and through that to sale or purchase orders).

## Technical details

The addon links `mrp.production` to `procurement.group` via a stored relation or
computed field and exposes utility methods like `get_procurement_group()` to retrieve
the group and related order/procurement lineage for traceability and reporting.
