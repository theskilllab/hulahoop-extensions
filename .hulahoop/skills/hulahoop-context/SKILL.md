# Hulahoop context

Read this skill at the start of each run. Use `run-contract` for the rules of your turn and `$HULAHOOP_INPUT` for the task you have been assigned. This skill explains the Hulahoop objects those instructions refer to.

## How work is organized

A **workspace** holds the team's projects, issues, milestones, artifacts, agents, skills, and workflow. Workspace data can live outside the repository you are editing.

A **project** groups work around a repository. Its repository and base bookmark tell Hulahoop where to prepare an agent checkout. A workspace can contain several projects.

An **issue** is a task. It has a key such as `HUL-4`, a title, description, acceptance criteria, priority, and status. Read the issue and its criteria from `$HULAHOOP_INPUT` before deciding what to do. An issue can refer to a milestone or artifact in its description even when the database has no formal link between them.

A **milestone** groups work toward a goal. It can have a description, target date, issues, and artifacts. A request to follow a milestone's design refers to material stored with that milestone; it does not mean the design file is present in the Git checkout.

An **artifact** is a file registered in Hulahoop, such as a prototype ZIP, screenshot, or document. Artifacts belong to the workspace and may also be associated with a project or milestone. Hulahoop stores their bytes outside the repository. Treat the displayed filename as a clue: spaces, punctuation, and capitalization in the stored filename may differ from the issue description.

## Agents and the workflow

An **agent** is a named worker with instructions, a model, a harness, and attached skills. A **run** is one agent's attempt at one turn on an issue. Several runs may contribute to one task; a successful process exit does not by itself mean the issue is finished.

`WORKFLOWS.md` defines which agents take turns in each status and which status changes are allowed. Common issue statuses are `backlog`, `todo`, `in_progress`, `in_review`, `blocked`, `done`, and `cancelled`. Read the current workflow when you need to understand the next handoff. Your own instructions and the current run input define the work for *this* turn.

A human question moves an issue to `blocked`. When a person answers, the answer appears in a later run's input. Ask for a decision when the task genuinely needs one; give the person the specific choice and the evidence you found.

**Lumi** is the workspace assistant. Lumi helps a person understand and organize work and can propose issue actions for the person to apply. Coding agents carry out turns assigned through the workflow. Refer a workspace-level decision to the person through your turn's question when it affects your task.

## Find the material before reporting it missing

1. Read `$HULAHOOP_INPUT`, including the issue, criteria, previous-turn context, and any answer to an earlier question. Check your checkout for repository files.
2. If the task names a prototype or other artifact, search by distinctive parts of its name. Account for spaces and punctuation. Check the artifact location available to your run, as well as the repository. An issue can mention a milestone artifact without being formally assigned to that milestone.
3. Inspect the file you found and check that it matches the task. For a ZIP prototype, list its contents and inspect the relevant screens or specifications.
4. If the artifact is inaccessible from your runner, state what you searched and ask for an accessible copy or path. Describe an exact search failure as a search failure; establish file absence only after checking the available artifact location.

Work in the checkout specified by the run input. Hulahoop manages the checkout and records the result of your turn. Follow `run-contract` for validation, handover, and how the turn ends.