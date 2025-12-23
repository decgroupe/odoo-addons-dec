Record the partner ZIP and city on manufacturing orders for logistics tracking.

- Adds stored related fields `partner_zip_id` and `partner_city_id` to `mrp.production`
  sourced from the partner, enabling filtering, grouping and kanban display of MOs by
  location.

## Technical details

**mrp.production**

Adds two stored related fields: `partner_zip_id` (Many2one to `res.city.zip` via
`partner_id.zip_id`) and `partner_city_id` (Many2one to `res.city` via
`partner_id.city_id`).

**View inheritance**

The module injects ZIP and city fields into the tree, form, search and kanban views. The
kanban view displays the ZIP with a map-marker icon alongside the partner information.
