Custom backend theme providing Enterprise-like styling and UI tweaks.

- Supplies SCSS/CSS and small view overrides to change the backend appearance (navbar,
  lists, forms, loading indicator, chatter, etc.)

## Technical details

The addon contains frontend assets under `static/src/` including:

- SCSS variables and theme files (`primary_variables.scss`, `web_theme_classic.scss`,
  `web_responsive.scss`) to style colors, spacing and responsive behavior.
- View and template overrides for core webclient pieces (navbar, activity menu, chatter)
  to adjust markup and classes.

This is a presentation-only module and does not change server-side business logic.
