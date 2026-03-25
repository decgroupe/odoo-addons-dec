Automatically generate a short reference code from the document page title.

- When creating a document page, a reference is auto-generated from the name
  by taking the first letter of each word (e.g. "Hello World" becomes
  "page_hw").
- Does not overwrite an existing manually-set reference.

## Technical details

**document.page**

Overrides `_onchange_name()` to generate a `reference` value when the name
changes and no reference is already set. The algorithm splits the name on
spaces, commas and apostrophes, then for each part takes the first lowercase
ASCII letter found. Parts with no letters (e.g. pure digits) are skipped.
