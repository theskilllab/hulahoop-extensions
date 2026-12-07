# MCP tool names, arguments and descriptions live in one table in crates/server/src/mcp/tools.rs

project fact

`TOOLS` feeds tools/list, argument checks and dispatch; adding a tool means a row there, a match arm in run_tools.rs or person_tools.rs, and a section in docs/MCP.md (the `the_docs_name_every_tool` test checks every tool and argument name).
