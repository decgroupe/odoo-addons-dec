Choose which unit of measure to use when picking a product.

- Adds a `picking_uom` selection field on product templates so users can choose between
  the default UoM and the purchase UoM for stock picking operations.

## Technical details

**product.template**

Adds a `picking_uom` selection field with two options: `default_uom` and `purchase_uom`.
The field is stored on the product template and displayed in the lots and weight group
on both the template and variant form views.
