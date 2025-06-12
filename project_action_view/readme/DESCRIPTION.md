Provides shortcuts to open the standard Project views (task and project) from task and
project records.

- When called from a `project.task`, the `action_view` method opens the task form or a
  list filtered to the selected tasks.
- When called from a `project.project`, the `action_view` method opens the project
  record and `action_view_all_tasks` opens an action displaying all tasks for the
  selected projects.

## Technical details

**Task shortcuts**

`project.task` is extended with helper methods that build or fetch the base actions from
the original `project` module and adapt them to the current recordset:

- `action_view_base()` returns the action defined by the XML id
  `project.action_view_task`.
- `action_view()` adjusts the returned action depending on `self.ids`: if multiple ids
  are present a domain is applied; for a single id the action is switched to the form
  view and `res_id` is set to open the specific task.

**Project shortcuts**

`project.project` also exposes:

- `action_view_base()` which constructs a multi-view action combining kanban, list and
  form views using the project views from the base module.
- `action_view()` that returns the base action adapted to the selected records (domain
  or res_id).
- `action_view_all_tasks()` that maps `task_ids` and delegates to the tasks'
  `action_view`, returning an action showing all tasks for the projects and ensuring an
  empty `context` to avoid side-effects.

These helpers keep the original `project` views and actions while providing convenient
shortcuts to open them in the current browsing context.
