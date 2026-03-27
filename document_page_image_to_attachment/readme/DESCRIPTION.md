Convert base64 inline images embedded in document pages into proper attachments.

- Convert embedded base64 images in `document.page` content into `ir.attachment` records.
- Replace data URLs with stable `/web/image/<id>?access_token=...` links in the page HTML.
- Intended to migrate existing pages that contain inline images; new pages already
	store images as attachments when saved.

## Technical details

**Model changes**

The module extends the `document.page` model and adds the public method
`action_convert_content_images_to_attachments` which calls a helper
`_convert_images_to_attachments`.

**How it works**

- It uses the `_image_dataurl` regex from `odoo.addons.mail.models.mail_message` to
	find base64 data URLs in the page `content` field.
- For each matched data URL the code creates an `ir.attachment` with `name`,
	`datas`, `res_model='document.page'` and `res_id=<page id>`, then calls
	`generate_access_token()` on the attachment.
- The original data URL is replaced by a `/web/image/<attachment_id>?access_token=...`
	URL and an `alt` attribute is added using the attachment name.
- If the base64 data is malformed the image is removed from the content and a
	warning is logged.
- Attachments are created using a cleaned context (`odoo.tools.misc.clean_context`) to
	avoid carrying web request context into the attachment creation.

**Notes for maintainers**

- The conversion is a one-shot operation: run the provided action on pages that
	need migration. New pages saved via the standard UI already create attachments.
- The implementation lives in `models/document_page.py` and relies on
	`ir.attachment` and `odoo.addons.mail.models.mail_message._image_dataurl`.

To regenerate the top-level `README.rst` after editing this file, run the
`oca-gen-addon-readme` wrapper via:

```
./sk-readme --addon-dir=odoo-addons/dec/dec-public/document_page_image_to_attachment
```

