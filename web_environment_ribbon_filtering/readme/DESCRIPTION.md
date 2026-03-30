Filter the web environment ribbon by database/environment to show contextual labels.

- Adds configurable filtering/display rules for the environment ribbon so managers see
  contextual badges or links depending on the current database or deployment
  environment.

## Technical details

The module provides a small controller and QWeb snippet that reads a configuration
(hard-coded or via settings) to decide which ribbon elements to show. It may add an
`env` context variable to templates so the ribbon can display database-specific
information.
