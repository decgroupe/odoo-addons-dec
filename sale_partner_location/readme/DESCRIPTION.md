Expose shipping partner ZIP and country on sales orders for filtering and grouping.

- Adds related fields `partner_shipping_zip_id` and `partner_shipping_country_id` to
  `sale.order` so teams can filter, group and search orders by the shipping address
  location.
- Displays the shipping ZIP code in tree views with a smaller font for a compact layout.

## Technical details

**sale.order**

Adds two stored related fields: `partner_shipping_zip_id` (Many2one to `res.city.zip`)
and `partner_shipping_country_id` (Many2one to `res.country`), both sourced from
`partner_shipping_id`.

**View inheritance**

The quotation and order tree views include the shipping partner and ZIP fields after the
partner column. The search view adds group-by filters for shipping ZIP and country. A
CSS class (`d_partner_shipping_zip_id`) reduces the font size of the ZIP column.
