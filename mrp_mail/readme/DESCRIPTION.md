Adds built-in mail alias support for manufacturing orders, allowing
incoming emails to be posted directly to a production order chatter.

- Automatically creates an internal email alias for new production
	orders (based on the production name) and attaches incoming emails
	as messages on the production chatter.
- Provides a small UI on the production form to view and edit the alias
	and to control accepted senders.

## Technical details

- The module extends the `mrp.production` model to include the
	`mail.alias.mixin` behaviour and a required `alias_id` Many2one to
	`mail.alias` (`models/mrp_production.py`).
- It overrides `_alias_get_creation_values` to set the alias target
	`alias_model_id` and to pass `alias_defaults` that include
	`parent_id` linking messages to the production record.
- Production records autocreate their alias on `create` and on `write`
	(unless `no_mail_alias_autocreate` is present in the environment
	context). The alias name is derived from the production `name` with
	slashes removed (`_clean_alias_name`).
- A form view extension (`views/mrp_production.xml`) adds an "Email"
	page to the production form showing the alias, the generated alias
	name and the `alias_domain` used for the final email address.
- Tests covering autocreation and alias behaviour are provided in
	`tests/test_mrp_mail.py`.

See `models/mrp_production.py`, `views/mrp_production.xml` and
`tests/test_mrp_mail.py` for implementation details and examples.
