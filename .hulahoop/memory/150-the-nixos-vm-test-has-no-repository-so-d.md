# The NixOS VM test has no repository, so doctor never asks for nix or direnv there

project fact

nix/vm-test.nix boots the service with an empty data dir (no repo row), so `hulahoop doctor` probes only jj/pi/claude (plus `tools` and `schema` lines). Its output is `ok|fail|skip <name> <text>`, one line per probe. An assertion like `assert "ok nix" in doctor` can therefore never hold after environments landed (HUL-76); assert the probe names instead. Simulate the exact VM case with `PATH=<dir with only jj> HULAHOOP_DATA=<temp serve dir> ./target/debug/hulahoop doctor`: prints ok jj, fail pi, fail claude, skip tools, ok schema, exit 1.
