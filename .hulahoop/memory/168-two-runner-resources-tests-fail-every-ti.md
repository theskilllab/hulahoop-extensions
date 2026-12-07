# Two runner resources tests fail every time inside the agent sandbox, whatever the change

project gotcha

On 2026-12-05, `just test` in an agent checkout failed only hulahoop-runner resources::tests::a_real_grandchild_in_its_own_group_is_measured_with_the_run (resources.rs:1166, only one group seen) and ::a_pause_stops_the_builds_and_not_the_agent (resources.rs:1036, "the build's group was never seen"), on a branch that changed no workspace crate. They read /proc for a second process group, which this sandbox does not show. They also fail when rerun alone. Check whether crates/ changed before treating them as a regression.
