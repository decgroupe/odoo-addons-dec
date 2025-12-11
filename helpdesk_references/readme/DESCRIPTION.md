Associate helpdesk tickets with related business documents (sales, purchases,
manufacturing, products, projects) to improve traceability.

- Add `helpdesk.ticket.reference` records that link a ticket to an external record via a
  generic `Reference` field. Supported models include sales, purchase orders and lines,
  manufacturing orders, BOMs, products and other tickets.

## Technical details

The module provides a small model `helpdesk.ticket.reference` with:

- `ticket_id` (Many2one to `helpdesk.ticket`).
- `model_ref_id` (Reference) storing the linked record; the selection is dynamically
  built by `_selection_model()` from a whitelist of supported model names.

`_selection_model()` resolves human-friendly labels for each allowed model by fetching
the `ir.model` name or the target model's `_description` so users see descriptive
options in the selection list.

The module also provides simple views and access rights to manage these references from
the ticket form. No data is duplicated — references only point to existing business
records to improve navigation and traceability.
