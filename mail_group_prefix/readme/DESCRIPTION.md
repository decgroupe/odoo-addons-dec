This module adds a configurable prefix to messages posted in mail groups so
subjects stay consistent and easy to identify.

- You can define a prefix per mail group (for example, a team or project tag).
- The prefix is automatically prepended when posting a message in that group.
- Existing client reply prefixes like Re: or Fwd: are normalized before applying
	the group prefix.

## Technical details

**Mail group field extension**

The module extends `mail.group` with a `subject_prefix` Char field used as the
source value for subject enrichment.

**Subject normalization**

`_remove_subject_client_prefix` removes common client reply/forward markers
(`Re:`, `Fw:`, `Fwd:` variants) before further processing.

**Posting hook**

`message_post` is overridden on `mail.group` to:

- read `subject` from kwargs,
- normalize it,
- inject the group prefix with `_add_subject_channel_prefix`,
- call `super()` with the updated subject.
