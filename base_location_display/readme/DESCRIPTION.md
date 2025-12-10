Improve how city ZIP entries display in selection fields and search results.

- Computes a better `display_name` for `res.city.zip` that includes the city name, state
  (if applicable), and country.
- Adds a `hide_state` toggle on `res.country` to optionally omit state names from the
  location display when states are not relevant for that country.

## Technical details

**res.city.zip**

Overrides `display_name` with a stored computed field via `_compute_new_display_name()`.
The format is: `"ZIP City, State, Country"` where the state is only included if the
country has `hide_state` set to False.

**res.country**

Adds a `hide_state` boolean field that controls whether the state is included in the
city ZIP display name. Injected into the country form view after the `name_position`
field.
