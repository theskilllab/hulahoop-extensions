# A machine without nix can be simulated on the agent machine by dropping PATH directories

project fact

nix, direnv, just, pi and claude each sit in their own /nix/store/.../bin directory here, so removing every PATH directory that holds one loses nothing else (jj, bwrap, git, curl, jq, cargo stay). With that PATH, on main at 3546b32, a host-only e2e loop (no flake or justfile, commands set with setRepoSettings, fake agent, sandbox on) reached in_review in 12 s; only `hulahoop doctor` failed, asking for pi and claude. No agent-side call records a repository's commands yet (HUL-111 not on main).
