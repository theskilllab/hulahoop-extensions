# cargo nextest's positional filter matches test names, not integration binary names

project gotcha

`cargo nextest run -p hulahoop-server turn_line` runs only the lib tests whose path contains that word (e.g. `engine::tests::turn_line::*`, 5 tests) and silently skips the acceptance tests in `crates/server/tests/turn_line.rs` (7 tests, named `a_blocked_task_has_no_turn_number`, …). Their binary is listed as `hulahoop-server::turn_line`, so filter with `-E 'binary(turn_line)'` (or `-E 'binary(<file-name>)'` for any `crates/*/tests/<file>.rs`). A plan's "verification" line copied as `nextest run -p X <file-name>` proves less than it looks.
