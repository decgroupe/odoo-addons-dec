Allow composing and sending emails with free-form recipient addresses.

- Extends the mail composer to accept free-text `To` and `Cc` fields so emails can be
  sent without linking to `res.partner` records.

## Technical details

The module inherits `mail.compose.message` and adds two fields:

- `email_to` (Text): free-form list of recipient email addresses.
- `email_cc` (Char): free-form carbon-copy addresses.

`_prepare_mail_values` is overridden to inject `email_to` and `email_cc` into each mail
dictionary returned by the super call, logging whenever an existing value is overridden.
This lets users send messages to arbitrary addresses without creating partner records.
