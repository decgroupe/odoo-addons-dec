Extend the procurement scheduler to retry and recreate purchase orders and manufacturing
orders for orphaned make-to-order moves.

- The module enhances the scheduler so that procurements for `make_to_order` stock moves
  that were canceled or whose generated PO/MO were deleted can be retried and recreated
  automatically.

## Technical details

The module inherits `procurement.group` and augments the scheduler run:

- `_run_scheduler_tasks` increases the reported number of tasks and calls
  `_retry_orphan_mto_moves` before delegating to the original scheduler behavior. It
  also supports `use_new_cursor` and `company_id` context propagation for correct
  multi-company processing.
- `_retry_orphan_mto_moves` locates MTO stock moves that need confirmation and attempts
  to re-confirm them (recreating procurements) while catching and logging `UserError`
  exceptions.
- Helper filters `_filter_mto_picking_moves_to_confirm` and
  `_filter_mto_production_moves_to_confirm` select moves that are eligible for retry
  based on state, procure method, location and absence of previously created
  purchase/production records.

This improves robustness for MTO workflows where downstream documents may have been
removed or canceled and need to be recreated by the scheduler.
