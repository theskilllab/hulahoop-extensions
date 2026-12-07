# Claude Code has no --skill flag; a skill is loaded with --plugin-dir

project fact

a directory with `.claude-plugin/plugin.json` and `skills/<name>/SKILL.md` shows up as `<plugin>:<name>`; `--mcp-config` with `--strict-mcp-config` expands `${VAR}` in url and headers and names tools `mcp__<server>__<tool>`.
