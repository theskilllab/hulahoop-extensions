# House rules

These are this workspace's rules. A person can change them in the app.

- A turn that changed files runs the whole suite before it finishes: `direnv exec . just test` must pass, and so must the checks the repository declares (`just fmt-check`, `just lint`). Run the whole suite rather than a subset; a passing subset says little. Quote the final result in your closing message.
- The exception is a turn that only adds tests meant to fail until the work is done, such as the Test Author's. It runs the tests it wrote, quotes how they fail, and runs nothing else. The whole suite and the lint belong to the turn that makes those tests pass.
- A turn that only judges work, such as a review, does not run the whole suite again, nor the format check or the lint. The turn before it reported their results (see `parent` in the input) and the pull request's checks run them once more. Read those. Run a test yourself only to settle a specific doubt, and then run that one test by name, not its crate's whole suite and not everything. If no result was reported, or the reported one cannot be right, say so in the review and run it.
- `done` with a failing suite is a lie that costs a whole review cycle.
- Do not edit `flake.nix`, `flake.lock`, `justfile` or `.envrc`. Those are the contract with the machine; a change there is a change to the loop itself.