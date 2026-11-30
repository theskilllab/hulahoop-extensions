# The contract

Everything in this repository depends only on what is written here. Nothing imports or copies code from Hulahoop.

**Draft.** Hulahoop's own documentation decides the final names when the endpoint ships. This file is then replaced by a copy of that documentation.

## Connection

- **Transport:** MCP over streamable HTTP.
- **`HULAHOOP_MCP_URL`:** the endpoint's full address, for example `https://hulahoop.example.com/mcp`.
- **`HULAHOOP_MCP_TOKEN`:** sent as `Authorization: Bearer <token>`.

Use HTTPS or a private network whenever the agent is not on the same machine as Hulahoop: the token crosses that connection.

## Tokens

| Token | Who sets it | What it can touch |
|---|---|---|
| Run token | Hulahoop, for each run | That run and its task. Dead when the run ends. |
| Personal token | A person, once | Whatever that person can do in the app. |

The endpoint lists only the tools the token may call.

## Tools for a run token

| Tool | What it does |
|---|---|
| `record_verdict` | End a review turn with pass or fail and the findings. |
| `ask_question` | Stop and ask a person. |
| `name_commit` | Say which commit this turn produced. |
| `save_note` | Save a note for later runs. |
| `search_notes` | Search saved notes. |
| `read_task` | The task, its plan and its status. |
| `read_comments` | The task's comments. |
| `list_artifacts`, `read_artifact` | Files attached to the task and its project. |
| `read_pull_request` | Failing checks and review comments on the task's pull request. |

## Tools for a personal token

| Tool | What it does |
|---|---|
| `updates` | What changed since a given time: tasks that moved, runs that finished or failed, questions waiting, pull requests ready to review. |
| `list_tasks`, `read_task`, `read_comments` | Browse tasks. |
| `create_task` | Create a task in the backlog. |
| `comment` | Comment on a task. |
| `answer_question` | Answer a question a task is waiting on. |
| `list_notes`, `archive_note` | Manage saved notes. |

## Rules

- Tools and optional arguments may be added. Existing names and required arguments do not change within a major version.
- Inside a run, a turn's result is whatever the agent reported through a tool. Hulahoop does not read results out of the closing message.
