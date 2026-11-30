# Maki

Maki connects to MCP servers itself, so there is no plugin. Setup is a snippet for `mcp.toml` and the skill folder.

## Windows (PowerShell)

1. Store the two values for your user account, then open a new terminal:

   ```powershell
   [Environment]::SetEnvironmentVariable("HULAHOOP_MCP_URL", "https://your-hulahoop-host/mcp", "User")
   [Environment]::SetEnvironmentVariable("HULAHOOP_MCP_TOKEN", "<a personal token from Hulahoop>", "User")
   ```

2. Append `mcp.toml` from this folder to `%APPDATA%\maki\mcp.toml` (create the file if it is not there).

3. Copy the skill:

   ```powershell
   Copy-Item -Recurse ..\skills\hulahoop "$env:APPDATA\maki\skills\hulahoop"
   ```

4. Start Maki and ask "what is new in Hulahoop?".

## Linux and macOS

1. Export the two variables from your shell profile:

   ```sh
   export HULAHOOP_MCP_URL="https://your-hulahoop-host/mcp"
   export HULAHOOP_MCP_TOKEN="<a personal token from Hulahoop>"
   ```

2. Append `mcp.toml` from this folder to `~/.config/maki/mcp.toml`.

3. Copy the skill:

   ```sh
   mkdir -p ~/.config/maki/skills && cp -r ../skills/hulahoop ~/.config/maki/skills/
   ```

## Reaching the host

The token crosses the connection between your machine and Hulahoop. Use an HTTPS address, or a private network such as a VPN. Maki checks HTTPS certificates against the operating system's certificate store; for a private certificate authority, see `ca_file` in Maki's MCP documentation.

## Not here

A Lua package (for a `/hulahoop` command or a notification when a task needs you) would have to live in its own repository, because Maki installs packages by repository address. None exists yet.
