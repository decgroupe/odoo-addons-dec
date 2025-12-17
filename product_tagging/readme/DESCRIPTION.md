This module adds product-level tagging features in the product catalog.

- It lets users assign existing tags directly on product templates.
- It adds a dedicated Tags page on product forms for quick tag management.
- It adds a dedicated Products page on tags so users can see and edit linked
	products from the tag itself.

## Technical details

**Product template tagging**

The module extends product.template with a Many2many field named tagging_ids.
This field uses the relation table tagging_product_tmpl and links each product
template to records of tagging.tags.

**Reverse relation on tags**

The module extends tagging.tags with a reverse Many2many field named
product_tmpl_ids, reusing the same relation table to keep both sides
synchronized.

**View integration**

The module inherits product.product_template_form_view and inserts a new Tags
page containing tagging_ids. It also inherits tagging.tags_form and inserts a
Products page containing product_tmpl_ids.

**Tag usage helper**

The model tagging.tags includes search_tagproduct, a SQL-based helper that
returns tag names and their usage count on products.
