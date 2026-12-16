#!/usr/bin/env bash
# Validates every settings file and that the two skill copies match.
set -euo pipefail
cd "$(dirname "$0")/.."

for file in package.json .claude-plugin/marketplace.json claude-code/.claude-plugin/plugin.json claude-code/.mcp.json pi/mcp.json; do
  python3 -c 'import json, sys; json.load(open(sys.argv[1]))' "$file"
  echo "ok    $file"
done

python3 -c 'import sys, tomllib; tomllib.load(open(sys.argv[1], "rb"))' maki/mcp.toml
echo "ok    maki/mcp.toml"

if ! diff -q skills/hulahoop/SKILL.md claude-code/skills/hulahoop/SKILL.md >/dev/null; then
  echo "the Claude Code copy of the skill differs from skills/hulahoop/SKILL.md; run: just sync" >&2
  exit 1
fi
echo "ok    skill copies match"

# One version everywhere.
versions=$(python3 - <<'PY'
import json
print(json.load(open("package.json"))["version"], json.load(open("claude-code/.claude-plugin/plugin.json"))["version"])
PY
)
read -r root plugin <<<"$versions"
if [ "$root" != "$plugin" ]; then
  echo "package.json is $root but the Claude Code plugin is $plugin" >&2
  exit 1
fi
echo "ok    version $root"

# The contract, both skill copies and the changelog name the tools docs/MCP.md documents.
python3 scripts/check_tools.py
