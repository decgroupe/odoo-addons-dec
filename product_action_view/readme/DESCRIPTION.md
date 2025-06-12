Provides quick action buttons to jump between product templates and their variants
directly from product and template forms.

- Adds a "Template" button on product templates to open the template view or the list of
  templates when multiple records are selected.
- Adds a "Variants" button to open the product variants view or list.

## Technical details

- **Views**: the view `product_action_view.product_template_form_view` inherits
  `product.product_template_form_view` and injects two `statinfo` buttons inside the
  `button_box` area.
- **Models and methods**:
  - `product.template` (`models/product_template.py`) implements `action_view_base()`,
    `action_view()`, `action_view_variants()` and an empty `action_view_template()`
    placeholder used by the inherited view.
  - `product.product` (`models/product_product.py`) implements similar methods to return
    the appropriate `ir.actions.actions` depending on the recordset size.
- **Behavior**: actions returned by `action_view()` choose a single-form view when one
  record is active or a list+form view with a domain when multiple records are selected.
  Buttons are shown/hidden using the `is_product_variant` flag.
- **Referenced XML ids**: `product.product_template_action`,
  `product.product_template_only_form_view`, `product.product_template_tree_view`,
  `product.product_normal_action`, `product.product_normal_form_view`,
  `product.product_product_tree_view`.
- **Data and fields**: the module does not create new models or persistent fields; it
  only adds view buttons and helper methods to existing models.

Compatible with standard `product` module actions and views.
