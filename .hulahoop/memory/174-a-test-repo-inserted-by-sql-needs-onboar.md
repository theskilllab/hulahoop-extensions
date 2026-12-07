# A test repo inserted by SQL needs onboarded_at set, or no ordinary task starts a run in it

project gotcha

Since migration 0055, start_run_spending refuses every task in a repository whose `repos.onboarded_at` is null, except that repository's onboarding task (issues.onboards_repo_id). A fixture that inserts into repos must add `onboarded_at` (any timestamp) unless it tests onboarding itself. In e2e scripts, create agents before addRepo: the first fetch starts the onboarding at once, and with no agent it blocks for a person.
