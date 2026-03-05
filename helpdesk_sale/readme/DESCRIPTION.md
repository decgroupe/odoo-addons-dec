This module lets support teams create quotations directly from helpdesk tickets.

- It adds a "Create a Quotation" action on open tickets.
- It creates a draft sale quotation prefilled with ticket information.
- It links the ticket and quotation with cross-references and closes the ticket
	after quotation creation.

## Technical details

**Ticket action**

The module extends `helpdesk.ticket` with `action_create_quotation()` and adds
the corresponding button in the ticket form header.

**Quotation creation logic**

For each selected ticket, it creates a `sale.order` with:
- `summary` formatted as `Case <number>: <name>`
- `origin` set to the ticket number
- `partner_id` copied from the ticket partner
- `date_order` set to current date

**Traceability and chatter**

It creates a `helpdesk.ticket.reference` entry to link the ticket to the new
quotation, then posts reciprocal chatter messages with direct links between both
records.

**Ticket closure**

Once quotation creation is completed, the ticket is moved to the done stage via
`close()`.
