Enhance partner search and identification using base location data.

- Improves `res.partner` name/search helpers to include or prioritize base location and
  address fragments so users can find partners by locality or stored location
  identifiers.

## Technical details

The module customises `name_get()` / `name_search()` behavior for `res.partner` and may
add helper computed fields (like `display_location`) combining `base_location`
components. It is intended for UI improvements and does not alter partner core data.
