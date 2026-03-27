Expose an HTTP JSON API to list server-wide and installed modules.

- Provides a simple JSON endpoint to return server-wide modules and the installed
  modules for a specified database, useful for integration or deployment automation.

## Technical details

An HTTP controller registers a JSON POST route (`/api/base_module_list/v1/Installed`)
that accepts a `dbname` parameter and returns a payload containing server-wide modules
and a sorted list of installed module names for the requested database. The route uses
the Odoo `Registry` to open a read-only cursor and runs as superuser to collect
`ir.module.module` rows.
