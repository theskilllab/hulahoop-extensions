# Changing a memories scope or kind needs a table rebuild that copies rowid

project fact

`memories.scope` and `kind` are SQL `check` lists (0033), so a new scope or kind means rebuilding the table. Copy `rowid` explicitly: note file names (`<rowid>-slug.md`) and `memories_fts` (content_rowid) hang on it, and the three FTS triggers go with the dropped table. Migrations already run with foreign keys off (db.rs `migrate`). Also: hulahoop-extensions' SKILL.md/CONTRACT.md list no scopes, so a scope change touches only run-contract.md, mcp/tools.rs and docs/MCP.md; the desktop has no notes screen.
