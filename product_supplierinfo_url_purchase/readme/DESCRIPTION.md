This module adds the supplier product URL to purchase order lines so buyers
can quickly open the supplier's product page when working on purchase orders.

- Adds a computed `Product Supplier URL` field on purchase order lines.
- Displays the URL in the purchase order line form and list views as a
	clickable link.
- The URL is computed from the selected supplier information for the
	product, taking the purchase order context (partner, quantity, date,
	UoM) into account.

## Technical details

**Model changes**

The module adds a computed `product_supplier_url` field on `purchase.order.line`.
The computation is implemented in `models/purchase_order_line.py` by
`_compute_product_supplier_url`, which uses the product seller selection
logic (`product_id._select_seller`) with parameters from
`line._get_select_sellers_params()` to find the matching `product.supplierinfo`.
If a seller with a `url` is found, the field is filled with that value; otherwise
it is left empty. The field is not stored and is recomputed when relevant
fields change (partner, product, quantity, uom, order date).

**Views**

The module inherits the purchase order and purchase order line views to show
the computed field. See `views/product_supplierinfo.xml` for the exact
`xpath` insertions: the field is inserted into the order line form and the
purchase order line tree view and uses the `url` widget to render clickable
links.

**Dependencies & caveats**

- Depends on `purchase` and `product_supplierinfo_url`.
- The value is computed at read-time and not stored, so it is not indexable or
	directly searchable.
- If no supplier info with a URL exists for the selected seller, the field
	remains empty.

Files of interest: `models/purchase_order_line.py`, `views/product_supplierinfo.xml`.
