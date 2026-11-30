# Pi

Pi connects to MCP servers itself, so there is no extension code. The repository is a Pi package that provides the `hulahoop` skill; the connection is one command.

## Your own session

1. Set the two variables where your shell will see them:

   ```sh
   export HULAHOOP_MCP_URL="https://your-hulahoop-host/mcp"
   export HULAHOOP_MCP_TOKEN="<a personal token from Hulahoop>"
   ```

2. Add the server and the skill:

   ```sh
   pi mcp add hulahoop --url "$HULAHOOP_MCP_URL" --bearer-token-env-var HULAHOOP_MCP_TOKEN
   pi install git:github.com/theskilllab/hulahoop-extensions
   ```

   The first command stores the address and the variable's name, not the token.

3. Run `pi mcp list` to check the connection, then start Pi and ask "what is new in Hulahoop?".

## Inside a Hulahoop run

Nothing to do. Hulahoop sets both variables and starts Pi with the server and the skill for that run.

## The same settings as a file

`mcp.json` in this folder is the equivalent entry for `~/.pi/agent/mcp.json`, or for Pi's `--mcp-config` flag.
