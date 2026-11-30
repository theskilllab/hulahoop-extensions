# hulahoop-extensions

Settings and guidance that connect a coding agent to [Hulahoop](https://github.com/theskilllab/hulahoop) through its MCP endpoint.

Pi, Claude Code and Maki all speak MCP themselves, so there is no bridge code here. Each harness gets two things:

- **A connection:** a few lines of settings that point the harness at Hulahoop's endpoint.
- **A skill:** one short guidance file, the same for all three, that tells the agent when to use which tool.

| Harness | Folder | Install |
|---|---|---|
| Claude Code | [`claude-code/`](claude-code/README.md) | a plugin, from this repository's marketplace |
| Pi | [`pi/`](pi/README.md) | this repository is a Pi package, plus one `pi mcp add` |
| Maki | [`maki/`](maki/README.md) | a snippet for `mcp.toml`, plus the skill folder |

## Two ways to use it

- **Your own session.** Set `HULAHOOP_MCP_URL` and `HULAHOOP_MCP_TOKEN` (a personal token from Hulahoop) and ask what is new, open a task, comment, or create one.
- **Inside a Hulahoop run.** Hulahoop sets the same two variables with a token limited to that run's task. The agent records its verdict, asks a question and reads its task through tools.

The same settings serve both. The token decides which tools the agent gets.

## Status

Written against contract version 1 of Hulahoop's MCP endpoint ([`docs/MCP.md`](https://github.com/theskilllab/hulahoop/blob/main/docs/MCP.md)). The settings have not yet been tried from each harness against a running server.

## Layout

- `CONTRACT.md`: what these settings depend on (address, tokens, tools).
- `skills/hulahoop/SKILL.md`: the guidance file. This is the one to edit.
- `claude-code/skills/hulahoop/SKILL.md`: a copy, because a Claude Code plugin must carry its own. `just sync` refreshes it and `just check` fails when the two differ.
- `package.json`: makes the repository a Pi package that provides `skills/`.

## Versions

One version covers everything in the repository. A release notes the Hulahoop version it was checked against.

## Checks

`just test` validates every settings file and that the two skill copies match. `nix develop` gives a shell with everything it needs.

The repository follows Hulahoop's repository contract (`flake.nix`, and a `justfile` with `setup` and `test`), so Hulahoop's own agents can work in it.
