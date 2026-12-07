# A per-repository cache already exists: cache/<repo id>, with five variables set in sandbox.rs

project fact

Every turn of a repository, flake or host, writes DATA_DIR/cache/<repo id> (exec/confine.rs::repo_cache). Confinement::apply in crates/runner/src/sandbox.rs points XDG_CACHE_HOME (xdg/), CARGO_HOME, npm_config_cache, npm_config_store_dir and pnpm_config_store_dir into it. Anything a tool keeps under $HOME is lost with the run's home (home/runs/<run>); anything in the checkout lasts for that task only. The Inbox lists tasks only: Blocked with a pinned comment (agent = question, server = stopped), so anything needing a person has to block a task.
