Restore company-related fields used on printed reports (backward compatibility).

- Adds display controls and computed helpers to include bank account information and a
  footer string on printed documents such as invoices and sales orders.

## Technical details

The addon extends `res.company` and `res.partner.bank`:

- `res.partner.bank` gains a `footer` boolean to mark bank accounts that should be shown
  on printed footers.
- `res.company` gains a computed `report_bank_footer` (Text) which concatenates visible
  bank accounts (name, account number, BIC) joined with " | ". The compute method
  depends on `bank_ids` and their display flags.

These fields are intended to be used by report templates to restore the legacy behavior
of showing selected bank accounts on printed documents.
