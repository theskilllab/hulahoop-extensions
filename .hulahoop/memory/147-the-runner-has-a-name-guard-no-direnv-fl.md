# The runner has a name guard: no direnv/flake.nix/just outside src/environment/

project convention

`crates/runner/src/environment/tests/names.rs` fails `just test` if any `.rs` under `crates/runner/src` (excluding `environment.rs`, `environment/**`, any `tests/` dir and `*_tests.rs`) contains `direnv` (any case), `flake.nix`, or the whole word `just` (any case, so the English word too). New runner code must reach the flake/host only through `crate::environment::Environment`; reword comments ("a moment ago" instead of "just") and keep fixtures in `tests/`.
