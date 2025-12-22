This module links manufacturing orders to their originating sale order,
providing a quick way for users to navigate from a sale to the related
manufacturing orders.

- Adds a read only `Source Sale Order` field on manufacturing orders.
- Adds a production stat button on sale orders to open related
	manufacturing orders or a single production form.

## Technical details

**Models and fields**

- `mrp.production` is extended with the field `sale_order_id` (Many2one
	to `sale.order`). The module sets this field at creation time by
	inspecting the `origin` and existing production or sale records. See
	`models/mrp_production.py` for the creation logic.
- `sale.order` is extended with `production_ids` (One2many to
	`mrp.production`) and a computed `production_count` integer. The
	compute and action are implemented in `models/sale_order.py`.

**Views**

- Sale order form: a stat button is added inside the `button_box` to show
	the number of related productions and to open them (`views/sale_order.xml`).
- Production form and filter: a readonly `sale_order_id` field is added
	on the production form and a filter field is added on the production
	search view (`views/mrp_production.xml`).

**Behaviour**

- When a production is created and its `origin` references a sale order
	or another production, the module links the production to the
	corresponding sale order and, when available, replaces `origin` with
	the sale `client_order_ref`.

**Tests**

- Basic tests are provided in `tests/test_mrp_sale_link.py` that cover
	the link behaviour and the views.

For implementation details, see the following files:

- models/mrp_production.py
- models/sale_order.py
- views/mrp_production.xml
- views/sale_order.xml

