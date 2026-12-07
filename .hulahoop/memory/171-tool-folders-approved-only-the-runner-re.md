# Tool folders: approved only; the runner refuses home, data and credentials

project fact

Migration 0054 adds `repo_tool_folders` (pending/approved/refused) + `repos.cache_variables`; `EnvironmentKind.records_tools` is the one switch (host true, flake false). The envelope sends approved folders only, fields left out when empty. `environment::of(recorded, dir, &Tools, &Machine)` returns a Box; `Host::with_tools` refuses home, the data dir and 14 credential places (fails the run); `Equipped::tool_path` = entries + own PATH; `read_dirs` -> `Confinement::read_also`; `cache_variables` -> `sandbox/cache.rs`, only when env lacks the name.
