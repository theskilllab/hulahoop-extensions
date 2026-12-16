# The contract

Everything in this repository depends only on what is written here. Nothing imports or copies code from Hulahoop.

This is a summary of **contract version 1**. The full reference, with every argument and result, is [`docs/MCP.md`](https://github.com/theskilllab/hulahoop/blob/main/docs/MCP.md) in Hulahoop; when the two disagree, that file is right.

## Connection

- **Transport:** MCP over streamable HTTP.
- **`HULAHOOP_MCP_URL`:** the endpoint's full address, for example `https://hulahoop.example.com/mcp`.
- **`HULAHOOP_MCP_TOKEN`:** sent as `Authorization: Bearer <token>`.
- **Other machines:** Hulahoop listens only on its own machine unless started with `--listen <ip>`.

Use HTTPS or a private network whenever the agent is not on the same machine as Hulahoop: the token crosses that connection.

## Tokens

| Token | Who sets it | What it can touch |
|---|---|---|
| Run token | Hulahoop, for each run | That run and its task. Dead when the run ends. |
| Personal token (`hat_…`) | A person, once | Whatever that person can do in the app, in the workspaces they belong to. |

The endpoint lists only the tools the token may call.

## Tools for a run token

All act on the token's own run and task.

| Tool | What it does |
|---|---|
| `record_verdict` | End the turn with `done`, `approved` or `changes_requested`. The findings stay in the final message. |
| `ask_question` | Stop and ask a person one question. |
| `return_task` | End the turn by returning the task to an agent that had its turn earlier in the same status (`to`: its name, `reason`), because that agent's output (the plan, the tests) must change before this turn can go on. Not for a decision only a person can make: that is `ask_question`. A second return to the same agent in one status is not carried out: the task goes to a person, with the reason as the question. |
| `name_commit` | Give the turn's commit its title. |
| `save_note` | Save a note for later runs (scope, kind, title, body). At most 3 per run. |
| `search_notes` | Search saved notes. |
| `read_task` | The task, its status, its pull request and its plan. |
| `read_comments` | The task's comments, optionally since a time. |
| `list_artifacts`, `read_artifact` | Files attached to the task, its plan, and its project's artifacts. |
| `read_pull_request` | Failing checks and unresolved review comments on the task's pull request. |

`record_verdict`, `ask_question`, `return_task` and `name_commit` only record; they take effect when the turn ends. A verdict, a question and a return replace one another: among `record_verdict`, `ask_question` and `return_task`, the last call wins.

## Tools for a personal token

| Tool | What it does |
|---|---|
| `updates` | What changed since a given time: tasks that moved, runs that finished, questions waiting, pull requests ready to review. Returns `now`, to pass as the next `since`. |
| `list_projects` | The projects, for naming one in `create_task`. |
| `list_milestones`, `list_agents` | The milestones and the agents of a `workspace`: the ids that `set_milestone` and `set_assignee` take. |
| `list_tasks`, `read_task`, `read_comments` | Browse tasks. A task is named by its key, such as `HUL-39`, or its id. |
| `list_runs` | A task's runs, newest first. |
| `read_run` | How one run (`run`, its id) ended: its status, the reason when it failed or was stopped, its turns, tokens and cost. |
| `read_costs` | What Cost control shows for a `period` (`today`, `3d`, `7d`, `30d` or `mtd`) and a `workspace`: in total, per day, per project, and per project and day. Every cost is an estimate at API rates, whether or not a subscription paid for it. |
| `create_task` | Create a task in the backlog. |
| `update_task` | Change a task's title and description (`task`, `title`, `body`). |
| `set_milestone` | Set or clear a task's milestone (`task`, `milestone`: an id or `none`). |
| `set_assignee` | Set or clear a task's assignee (`task`, `assignee`: an agent id, `me` or `none`). |
| `comment` | Comment on a task. Mentions act as they do in the app. A comment on a Blocked task starts nothing. |
| `comment_and_resume` | Comment on a Blocked task and resume it in one step (`task`, `body`): the comment is stored, then the task resumes as Resume in the app does, and the agent that starts reads the comment. Refused wherever the plain Resume is not offered; on an agent's question, use `answer_question`. Cannot be undone. |
| `answer_question` | Answer the question a blocked task is waiting on (`task`, `answer`); the agent that asked resumes. A mention in the answer of an agent the task's status names gives that agent the next turn, before the agent that asked. With `send_on: true` the answer is sent on without a turn: the agent that asked gets no run, the answer stays on the task for the next agent, and the task goes where its finished turn would have sent it. |
| `list_notes`, `archive_note` | Manage saved notes. |
| `move_task` | Move a task to another status, where the workflow allows it. May start a run. |
| `cancel_run`, `retry_run` | Stop a task's live run, or start its last failed, timed out or cancelled run again. |
| `set_priority` | Change a task's priority. |
| `abandon_task` | Close a task that will not be done (`task`, `reason`). `move_task` cannot do this. |

## Rules

- Tools and optional arguments may be added. Tool names, required arguments and result fields are not renamed or removed.
- The endpoint answers one JSON-RPC request per `POST`, with no session and no event stream.
- Inside a run, Hulahoop still reads its text markers for now, and a tool result wins over a marker. The markers are being removed; nothing here relies on them.
