This module helps identify city name duplicates and problematic capitalization in the
`res.city` model to aid data cleaning and normalization.

- Shows how many uppercase letters appear in a city name (`caps_count`).
- Computes the uppercase ratio among alphabetic characters (`caps_ratio`).
- Builds a simplified, accent-free `normalized_name` used to detect duplicates.

## Technical details

The module inherits `res.city` and adds the following computed, stored fields:

- `caps_count` (Integer): number of uppercase alphabetic characters in `name`.
- `caps_ratio` (Float): `caps_count` divided by total alphabetic characters in `name`.
- `normalized_name` (Char): accent-free, lowercase-only version of `name` with
  non-letter characters removed (used for duplicate detection).

All fields are computed in `_compute_caps`, which depends on `name`.

The module also overrides `read_group` to filter aggregated results when grouping by
`normalized_name`, returning only groups whose count is greater than 1. This makes it
easy to list candidate duplicate city names in grouped views.

Views added by the module expose the computed fields so users can sort and inspect
cities with abnormal capitalization or potential duplicates.

A minimal test (`tests/test_base_location_count_caps.py`) validates the core behaviour:
computation of the fields and the duplicate filtering logic.

Implementation notes:

- Uses `odoo.tools.remove_accents` to normalize strings.
- `ascii_lowercase` from the standard library is used to filter characters.

This description focuses on what the module provides and how it performs duplicate
detection so administrators can quickly identify and clean city name data.
