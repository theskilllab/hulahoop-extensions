# Both harnesses can pin and resume a session by id; a tools-unreachable run is not retried by the sweep

project fact

Claude Code takes `--session-id <uuid>` then `--resume <uuid>`; Pi takes `--session-id <id>` (creates or reuses) with `--session-dir`, and runs with `--no-session` today. `resume.rs` retries only errors like "the runner stopped heartbeating" or "the host ran out of memory"; the tools-unreachable error is categorised `runner` but is not in that list.
