# The choosing-turn prompt is CHOOSE_REPOSITORY_HOW in skills.rs; the 2000-line diff limit only raises a flag

project fact

Words for a turn that chooses its repository live in `crates/server/src/skills.rs` (`CHOOSE_REPOSITORY`, `CHOOSE_REPOSITORY_HOW`), not in `skills/run-contract.md` (that file is in every prompt). `settle_repository` (repo_choice.rs) is called from two places in `complete_run`, so anything tied to "the choice was applied" belongs inside it. Going over `DIFF_LINE_LIMIT` (2000, tests included) only adds the `LargeDiff` run flag in `crates/core/src/diff.rs`; it fails nothing.
