# Engine seams for a task that must run outside WORKFLOWS.md

project fact

A task the server drives itself needs four hooks: `dispatch_if_agent_owns` (engine/issues.rs; an answered question resumes through it), the preflight gate in `start_run_spending` (engine/runs.rs), and in `complete_run` (engine/runner_api.rs) the `judged` flag plus the Succeeded arm (publish_head, settle_repository, advance_after_turn). Question, parked and failed paths already block with a pinned comment, so they reach the Inbox unchanged. `move_to(Done)` is safe without a head: it only retires the checkout. Nothing is pushed unless publish_head or a PR job runs.
