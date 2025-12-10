Auto-assign tags to project tasks on create or update (extensible skeleton).

- Provides a generic mechanism to automatically link existing tags to `project.task`
  records when they are created or updated. The module is designed as a reusable
  skeleton to be extended by other modules.

## Technical details

`project.task` is extended to trigger automatic tagging when tasks are created
(`create`) or updated (`write`). Key methods:

- `_need_auto_tag(vals)` (default False) — override to detect whether a task needs
  tagging based on the incoming values.
- `_get_auto_tag_data()` — return `(origin, tag_id)` describing the external origin and
  the tag to apply.
- `_auto_tag()` — internal helper that writes the tag to the task while preventing
  recursive tagging via the `auto_tag_origin` context flag.

This design lets other addons implement domain-specific tagging logic by overriding the
small extension points without changing the core behavior.
