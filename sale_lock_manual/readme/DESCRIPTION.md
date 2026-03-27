Allow manual locking and unlocking of `sale.order` to prevent edits.

- Provides buttons and security checks so users with the correct access can lock a sale
  order to freeze its content and later unlock it if changes are required.

## Technical details

The module adds a boolean `is_locked` field on `sale.order` and `action_lock()` /
`action_unlock()` server methods. It also adds view buttons and access-control checks;
when `is_locked` is True, the form views may switch to read-only for users without
override rights.
