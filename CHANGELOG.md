# Changelog

## 0.1.0 (unreleased)

- First layout: the shared `hulahoop` skill, the Claude Code plugin, the Pi package and the Maki settings.
- Tool names and guidance follow contract version 1, as Hulahoop's `docs/MCP.md` documents it.
- Guidance for the steering tools (`move_task`, `cancel_run`, `retry_run`, `set_priority`): only on the person's explicit request.
- The contract and the skill name the eight newer person tools: `update_task`, `set_milestone`, `set_assignee`, `abandon_task`, `list_milestones`, `list_agents`, `read_run` and `read_costs`. Editing waits for a yes, abandoning only on the person's explicit request, and every reported cost is said to be an estimate at API rates.
