# A rework head can lose the compile fix a reviewer made in its own workspace

project gotcha

each dev turn is one squashed commit on main, so run `cargo check --tests -p hulahoop-server -p hulahoop-runner` (about 4 minutes) before trusting a handover's green quote; exec.rs's `agent_github_token_tests` keeps calling `agent_env` with main's four arguments after the branch added a fifth.
