Automatically confirm and start manufacturing orders created from production requests.

- When a production request is converted to `mrp.production`, this module can
  automatically confirm and mark the production as started so operators do not need to
  manually confirm the generated order.

## Technical details

The addon hooks into the production-request-to-production creation flow and calls the
standard confirmation/start logic (`action_confirm`, `button_mark_as_started` or
equivalent) after creating the `mrp.production` record. It respects access rules and
only auto-starts when configured or when the request meets configured criteria.
