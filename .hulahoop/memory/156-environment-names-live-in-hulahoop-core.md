# Environment names live in hulahoop-core; repo_recordings says who set each value

project fact

Since migration 0051, `crates/core/src/environment.rs` is the one list of environments (`FLAKE` "flake"/"nix flake", `HOST` "host"/"host tools", `kinds()`, `kind(name)`): the runner's Flake/Host take names from it and the server serves `Query.environments` from it, so nothing else may name one. Provenance of a repo's environment/setup/format is `repo_recordings(repo_id, field, set_by person|run|upgrade, user_id, run_id, set_at)`, pk (repo_id, field): any recording blocks a run, and `Recording::by_person()` is the rule HUL-111 keeps. Note 153 is outdated.
