# A run's repository onboarding note is memories[0] onboarding.md plus a prompt section

project fact

After migration 0052, MemoryService::index(issue, repo_id, agent, budget) also returns MemoryIndex.onboarding (the live repository/onboarding note of the run's repo). build_spec puts it first in memories as onboarding.md, outside the budget. compose_prompt renders "# How to work in this repository", and the runner writes .hulahoop/memory/onboarding.md. The index holds ordinary repository notes for the run's own repo only. search_notes reaches every repo of the project, and each result names its repository. Onboarding never goes stale or into the archive.
