Adds support for Cedex identifiers on postal codes and adjusts the computed city name
when a `cedex` is present.

- Adds a `cedex` `char` field on `res.city.zip` to store Cedex identifiers (free-text or
  the literal `cedex`).
- Extends the city formatting to include the Cedex label or number (for example: "Paris
  Cedex" or "Paris Cedex 12") via `res.city.zip.format_city_name_with_cedex()`.
- Ensures uniqueness of zip codes within a city including the `cedex` value via an SQL
  unique constraint.
- Adjusts `res.partner` city computation so partners using a zip with a `cedex` have
  their `city` field display the Cedex-enhanced name.

## Technical details

- `models/res_city_zip.py` extends `res.city.zip` adding the `cedex` field and a
  `_sql_constraints` rule: `UNIQUE(name, cedex, city_id)`.
- The method `format_city_name_with_cedex(prefix="")` builds the localized city name
  including `Cedex` when appropriate. It accepts a `prefix` (usually the city name) and
  returns the adjusted name.
- `models/res_partner.py` overrides the partner city computation to prefer the
  Cedex-enhanced city name when the partner's `zip_id` carries a `cedex` value.

See `models/res_city_zip.py` and `models/res_partner.py` for the implementation.
