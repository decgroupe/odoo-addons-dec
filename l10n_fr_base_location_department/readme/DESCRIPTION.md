This module improves French postal location management in Base Location by
adding department information on ZIP code entries and keeping city geographic
data consistent.

- ZIP code records expose the related department and state directly.
- Form and list views of city ZIP codes display these extra fields for faster
	back-office checks.
- A post-install process fills missing city department/state values from ZIP
	codes for French territories.

## Technical details

**Model extension**

The module extends `res.city.zip` with a related `department_id` field pointing
to `city_id.department_id`, constrained by `state_id` through a domain.

**View inheritance**

Two inherited views on `base_location` insert `department_id` and `state_id`
after `city_id` in:

- `base_location.city_zip_form`
- `base_location.city_zip_tree`

**Post-init normalization hook**

`set_department_and_state_on_res_city` computes departments for French city ZIP
codes (including overseas territories and Corsica-specific logic for 2A/2B),
then writes missing `department_id` and `state_id` on `res.city` records.

**Constraint override compatibility**

`res.city` overrides `name_state_country_uniq` with a no-op SQL check to avoid
conflicts with department-driven normalization behaviour in this integration.
