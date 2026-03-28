Prevent a database copy from fetching e-mails from other databases.

This module restricts which databases are allowed to fetch e-mails from a
given IMAP/POP server. It is useful to avoid a test or staging database
connecting to a production mailbox and unintentionally processing/consuming
production e-mails.

## Technical details

This module extends the `fetchmail.server` model and adds the
`allowed_databases` field (a comma-separated string, default: "*"). The
behaviour is enforced in an override of `fetch_mail` which filters the set of
servers used to fetch messages according to the current database name.

The module also honours the global Odoo config option `db_fetchmail_allowedlist`
which can contain a comma-separated list of database names allowed to fetch
messages. The configuration is cached via `ormcache()` for efficiency.

Implementation notes:

- Field: `allowed_databases` on `fetchmail.server` (default: `*` means allow all)
- Config option: `db_fetchmail_allowedlist` (comma-separated list)
- Method: override of `fetch_mail` to exclude servers when the current
	`cr.dbname` is not allowed

See `models/fetchmail.py` for the exact implementation.
