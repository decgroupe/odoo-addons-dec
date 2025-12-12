This module extends mass editing so you can post an internal note to the
chatter of every selected record in a single action.

- It adds a rich-text Log Note field in the mass editing wizard.
- The note section is only shown when the target model supports chatter.
- When confirmed, the note is posted as an internal message on each selected
	record.

## Technical details

**Wizard extension**

The module inherits `mass.editing.wizard` and adds two fields:

- `chat_message` (Html) to store the message body,
- `chat_enabled` (Boolean) to control UI visibility.

**Chatter capability detection**

`default_get` inspects the target model from `server_action_id` and enables the
chat block only if inherited modules include supported thread mixins
(`mail.thread`, `mail.thread.cc`, `mail.thread.blacklist`).

**Message posting flow**

The wizard `create` is overridden to reuse context (`active_ids`,
`server_action_id`) and post one `mail.mt_note` message per target record when
the provided HTML message contains at least 4 non-whitespace plain-text
characters.
