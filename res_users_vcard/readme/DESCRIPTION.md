This module provides downloadable contact cards for employees.

- It generates a VCard file from employee and company information.
- It exposes a simple public URL to retrieve a contact file by work email.
- It makes it easier to share and import employee contact details into phones and mail
  clients.

## Technical details

**VCard generation**

The module extends `hr.employee` with `_generate_vcard()` to build a VCard 2.1 payload
including name, organization, title, email, mobile/work phones, work address, and
website.

**HTTP endpoint**

It adds `/vcard/<email>.vcf` through an `http.Controller`. The route searches
`hr.employee` by `work_email` (sudo), generates the VCard content, and returns it as an
attachment response with VCard headers.

**Data source mapping**

Address and phone values are read from the employee work address partner (`address_id`),
while employee identity and role fields come from `hr.employee` and company name from
`company_id`.
