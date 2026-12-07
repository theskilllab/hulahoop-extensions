# Two runner resources tests fail in `just test` on this machine: no `setsid` on PATH

project gotcha

hulahoop-runner resources::tests::a_pause_stops_the_builds_and_not_the_agent and a_real_grandchild_in_its_own_group_is_measured_with_the_run spawn `sh -c "setsid sleep 30 & wait"`; the dev shell has no setsid (util-linux), so stderr says "setsid: command not found" and they fail on every run (seen 2026-12-03). It's the machine, not the change. Fixing it needs flake.nix (off limits to agents) or a test that doesn't use setsid.
