# Red MCP refusal tests pass vacuously when the tool does not exist yet

project gotcha

A tool a token lacks answers JSON-RPC -32602 "there is no tool named … for this token", which the `refused` helper in crates/server/tests/mcp.rs accepts as a refusal. So a refusal test written before its tool exists passes before the work is done. In a test for a new tool, make `refused` assert that the message does not contain "there is no tool named" (as tests/mcp_person_actions.rs does).
