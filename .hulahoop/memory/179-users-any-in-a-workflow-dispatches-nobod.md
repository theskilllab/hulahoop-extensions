# `Users: any` in a workflow dispatches nobody: the parser drops bare `any`, and the queue holds names only

project gotcha

In crates/core/src/workflow.rs `names_in` filters the exact word `any`, so `Users: any` leaves the section a person's. `Users: any agent` sets `any_agent` (owner Agent) but `turn_agents` returns names only, so dispatch finds no name and the start is refused. `turn_agent_id` resolves the name `any` to the least recently run agent, yet no caller passes it. The order of `any` against names on a line is not kept in `agents`/`any_agent`.
