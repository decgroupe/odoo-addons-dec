Auto validate linked stock moves.

- When a stock incoming move is validated, automatically validate its
	linked (destination) moves if those moves have the `Auto Validate`
	flag enabled. This speeds up common workflows where incoming receipts
	should immediately trigger and complete downstream deliveries.

## Technical details

This module adds an `auto_validate` boolean field on `stock.move` and
implements the auto-validation logic in an override of the move finishing
flow.

**Field**

- `auto_validate` (Boolean) on `stock.move`. When set on a move, any
	downstream moves linked via `move_dest_ids` will be validated when the
	current move is finished.

**Implementation**

- The module inherits `stock.move` and adds the `auto_validate` field in
	`models/stock_move.py`.
- `_action_done` is extended to call a helper `_action_auto_validate` for
	each move that finished.
- `_action_auto_validate` finds linked `move_dest_ids` that are in the
	`assigned` state and have `auto_validate=True`. For these moves it:
	- unreserves them if the source move quantity became zero,
	- otherwise sets `quantity` and `picked` to mark them ready, and
	- calls `_action_done()` on the set so they are validated (and their
		pickings may be completed).

**Views**

- The `auto_validate` field is added to the stock move form and tree views
	so users can toggle it per move (see `views/stock_move.xml`).

See `models/stock_move.py` and `views/stock_move.xml` for the exact
implementation.
