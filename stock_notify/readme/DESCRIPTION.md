Send a notification to the picking chatter when a stock move with
`notify_assigned` set becomes `assigned`, so the picking owner is
prompted to pick and validate the related picking.

- Adds a boolean field `notify_assigned` on `stock.move` to control
	whether a notification should be posted when the move is reserved.
- When a move transitions to state `assigned` and `notify_assigned` is
	truthy, the module posts a `mail.message` on the related picking
	containing the product name and a short instruction to validate the
	picking (`models/stock_move.py`).

## Technical details

- The module extends `stock.move` with the boolean field
	`notify_assigned` and overrides `write()` to detect state changes to
	`assigned`. For matching moves the module calls
	`picking_id.message_post(...)` with a localized body and the
	`mail.mt_note` subtype.
- The notification subject includes the picking `group_id` name when
	present to help recipients identify the relevant operation.

## Tests

- Tests in `tests/test_stock_notify.py` cover the behaviour:
	- no message is posted when `notify_assigned` is False,
	- a message is posted when `notify_assigned` is True and the move
		becomes assigned,
	- the message body contains the product display name,
	- no message is posted for unrelated state changes.

See `models/stock_move.py` and `tests/test_stock_notify.py` for details.
