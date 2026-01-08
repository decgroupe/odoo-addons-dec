This module exposes selected image and avatar binary fields through Odoo's public image
routes so images can be embedded in public pages, emails, or external sites.

- Public image serving: make image and avatar fields available through Odoo's
  `/web/image` endpoints for use in public pages, emails or third-party integrations.
- Caching-friendly responses: preserves Odoo's image response headers (ETag,
  Cache-Control) so clients and CDNs can cache served images efficiently.
- Limited scope: only specific binary fields are treated as public; other binaries keep
  normal access checks.

## Technical details

**Public image access**

The module inherits from `ir.binary` and overrides
`_find_record_check_access(self, record, access_token, field)`. When the requested
`field` is one of the known image/avatar fields, the method returns `record.sudo()`
which allows Odoo's existing image controller to read and serve the binary without
requiring an access token.

Fields treated as public by this module:

- `image_1920`, `image_1024`, `image_512`, `image_256`, `image_128`
- `avatar_1920`, `avatar_1024`, `avatar_512`, `avatar_256`, `avatar_128`

For any other field, the override delegates to the parent implementation and normal
access checks apply.

**Effects and caveats**

- By returning `record.sudo()` for the listed fields the module bypasses record-level
  access control for those binary fields only; it does not alter model ACLs or
  permissions for other fields or methods.
- Admins should review which models expose image/avatar fields before installing the
  module, since sensitive images stored in those fields would become publicly
  retrievable.
- The module integrates with Odoo's existing image-serving routes so caching headers and
  filename handling produced by the core remain available. See the module tests for
  examples of expected ETag and `Content-Disposition` headers.

**Relevant files**

- `models/ir_binary.py` — override implementing the access change.
- `__manifest__.py` — module metadata and `web` dependency.
- `tests/test_web_public_images.py` — HTTP tests that verify public image serving and
  response headers.
