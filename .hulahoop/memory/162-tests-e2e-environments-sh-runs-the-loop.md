# tests/e2e/environments.sh runs the loop on host and/or flake repos; host mode strips nix tools from PATH

project fact

`bash tests/e2e/environments.sh host` (about 20s) or `flake host` (about 50s) runs server, runner and fake agent with the sandbox on, then `hulahoop doctor`. HULAHOOP_BIN overrides the binary. Without `flake` it drops every PATH directory holding nix/direnv/just/pi/claude, so it reproduces a machine without nix on the agent machine. To check that it goes red, make Host::argv in crates/runner/src/environment/host.rs prefix `direnv exec .`, run it, then revert.
