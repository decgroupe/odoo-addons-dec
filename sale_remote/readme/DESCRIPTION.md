Allow controlled remote RPC operations on sales (create lines remotely).

- Exposes a secured RPC endpoint to create or update sale order lines programmatically
  from external systems when direct integration is required.

## Technical details

The addon provides a controller method / JSON-RPC handler that accepts requests to
add/modify a line on a `sale.order`. It performs access checks, validates product and
quantity, and uses the ORM to create the line, returning the line id or an error
payload.
