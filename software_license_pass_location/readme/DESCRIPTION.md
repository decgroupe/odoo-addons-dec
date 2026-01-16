Record partner city and ZIP on software license passes and show them in views for
clearer delivery and reporting information.

- Adds stored related fields that surface the partner's ZIP and city on the license pass
  record for display and searching.
- Shows the partner ZIP in tree, form and search views so lists and filters can include
  location data.

## Technical details

**Fields added**

The module extends `software.license.pass` with two stored related fields:

- `partner_zip_id` (Many2one to `res.city.zip`) — related to `partner_id.zip_id`, stored
  for faster searches and display.
- `partner_city_id` (Many2one to `res.city`) — related to `partner_id.city_id`, stored
  for convenience.

These are defined in `models/software_license_pass.py` as `related` fields and do not
duplicate partner data; they reflect the current partner's city/ZIP.

**Views updated**

The module inherits and adapts the license pass tree, form and search views to insert
the `partner_zip_id` field next to `partner_id`, improving readability and enabling
filtering by ZIP from the search view. See `views/software_license_pass.xml` for the
exact view inheritance snippets.

**Caveats**

- Because the fields are `related`, their values depend on the presence of
  `zip_id`/`city_id` on the partner. If partner data is incomplete, the related fields
  will be empty.
- No data migration is performed; the fields are computed from existing partner
  relations and stored on write.

**Relevant files**

- `models/software_license_pass.py` — related field definitions.
- `views/software_license_pass.xml` — view inheritances inserting `partner_zip_id` into
  tree/form/search views.
- `__manifest__.py` — module metadata.
- `tests/test_software_license_pass_location.py` — automated tests for the feature.
