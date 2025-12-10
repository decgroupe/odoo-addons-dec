Bridge the subcontracted service flag with the built-in service-to-purchase field.

- Adds a `property_subcontracted_service` boolean on product templates that reads from
  and writes to the standard `service_to_purchase` field, avoiding duplicate
  configuration for subcontracting flows.

## Technical details

**product.template**

Adds `property_subcontracted_service` as a computed/inversed boolean field. The compute
method reads `service_to_purchase` and the inverse method writes back to it. The field
is declared with `company_dependent=False` to override the default company-dependent
behavior from the `subcontracted_service` dependency.

**View inheritance**

Removes the original `property_subcontracted_service` field from the subcontracted
service form view (with high priority) since the field is now handled through the
standard `service_to_purchase` mechanism.
