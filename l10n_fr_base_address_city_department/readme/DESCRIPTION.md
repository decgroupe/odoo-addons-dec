Add a department reference on city records for French address data.

- Stores the administrative `department_id` for cities so addresses can be associated
  with the French departmental division used in regional reporting and localization.

## Technical details

The addon adds a `department_id` Many2one on the city model (used by `res.partner`
address records). It includes view snippets and a small data model mapping to help
populate the field when importing or creating cities.
