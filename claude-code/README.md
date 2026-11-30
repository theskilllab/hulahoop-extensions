# Claude Code

A plugin with two parts: the connection to Hulahoop's MCP endpoint (`.mcp.json`) and the `hulahoop` skill.

## Your own session

1. Set the two variables where your shell will see them:

   ```sh
   export HULAHOOP_MCP_URL="https://your-hulahoop-host/mcp"
   export HULAHOOP_MCP_TOKEN="<a personal token from Hulahoop>"
   ```

2. Install the plugin:

   ```sh
   claude plugin marketplace add theskilllab/hulahoop-extensions
   claude plugin install hulahoop@hulahoop-extensions
   ```

3. Start Claude Code and ask "what is new in Hulahoop?".

## Inside a Hulahoop run

Nothing to do. Hulahoop sets both variables and loads the plugin for the run.

## Notes

- The plugin holds no token. With either variable unset, the server fails to connect and Claude Code works as before.
- The skill in `skills/` is a copy of `../skills/hulahoop/SKILL.md`. Edit that one and run `just sync`.
