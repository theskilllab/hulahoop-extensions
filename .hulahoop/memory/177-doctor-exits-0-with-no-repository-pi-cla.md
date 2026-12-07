# doctor exits 0 with no repository: pi/claude are `skip`, not `fail` (note 150 is outdated)

project fact

Measured 2026-12-06 with `target/debug/hulahoop` on the agent machine: `HOME=<tmp> HULAHOOP_DATA=<tmp> PATH=<dir with only jj>:/usr/bin:/bin hulahoop doctor` prints `ok jj`, `skip pi not installed; no agent uses it`, `skip claude ...`, `skip tools no server is running ...`, `ok schema no database yet`, `all prerequisites present`, exit 0. `Probe.needed` comes from `InUse::needs(adapter)` (agents' adapters + Lumi), so pi/claude only fail when a database records an agent using that harness. Memory 150's "fail pi, fail claude, exit 1 with no repository" predates that and is wrong now.
