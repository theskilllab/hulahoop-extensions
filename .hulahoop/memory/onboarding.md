# Onboarding: hulahoop-extensions (flake, `just setup`, no formatter)

repository onboarding

What it is: settings files and one skill that connect Pi, Claude Code and Maki to Hulahoop's MCP endpoint. No code to build, no dependencies to install.

Environment: flake. `flake.nix` gives just, python3 and git; `.envrc` is `use flake`. Run commands as `direnv exec . <command>`.

Setup: `just setup`. It is a no-op (`@true`); the dev shell provides everything.
Format: none. There is no formatter.
Test: `direnv exec . just test` (same as `just check`, and as CI's `bash scripts/check.sh`). Takes about a second.
Lint: none. The house rules name `just fmt-check` and `just lint`, but this justfile has neither recipe; `just test` is the only check.
Run one test: none. `scripts/check.sh` is a single script with no selector; run the whole thing.

What the check covers: each JSON settings file parses (package.json, .claude-plugin/marketplace.json, claude-code/.claude-plugin/plugin.json, claude-code/.mcp.json, pi/mcp.json), maki/mcp.toml parses, the two skill copies are identical, and the version in package.json equals the one in the Claude Code plugin.json.

Unusual:
- Edit `skills/hulahoop/SKILL.md` only, then run `just sync` to refresh the copy at `claude-code/skills/hulahoop/SKILL.md`. The check fails when the two differ.
- A version bump must change both package.json and claude-code/.claude-plugin/plugin.json.
- The Hulahoop server repository carries a hash-pinned copy of this skill (crates/server/skills/hulahoop.md); a change here comes first and is copied there afterwards.
- `.envrc` is listed in .gitignore although it is in the tree.
- Recipes: setup, test, check, sync. Nothing else.
