# Tech debt

Some work is left for later on purpose: a column kept so old readers still work, a cleanup that has to wait for a release, a review finding that does not block this task. Each of these is tech debt. Unless someone writes it down, it is forgotten.

Propose a task for every piece of debt **you** leave or find in this turn. A person reads your proposals and decides what becomes a task. A proposal is not a task: nothing is filed until a person accepts it.

## What counts

- Compatibility you added: old columns, fields, flags, fallbacks or code paths kept only so something older keeps working.
- Work you deferred: a migration step, cleanup or refactor that has to wait for a release or for another task.
- Non-blocking findings: something a review found (or you noticed) that is real but outside this task's scope, such as a performance problem, a missing test or a duplicated helper.
- Known limits: a case the change does not handle and the task did not ask for.

Each kind of debt above needs its own proposal. These do not count:

- Work the task asked for and you have not done yet. Say what is missing in your handover instead.
- Style preferences, or anything you can fix in a minute inside this task's scope. Fix those now.
- Debt an existing task already covers. Name that task in your handover instead of proposing it again.

## How to report it

Call `propose_task` once for each piece of debt, before you end your turn:

- **title:** a short title a task could use, written as an imperative.
- **body:** three short parts.
  - **Where:** the files, tables or symbols involved, with paths.
  - **Why later:** why it is not done now.
  - **When:** when it can be done safely, for example "after 0.1.0 ships" or "once nothing reads `artifacts.filename`".
- **reason:** one line saying why this is worth a task.

Example:

```
title:  Drop the single-file columns from artifacts
body:   Where: `artifacts.filename/mime/size/sha256/kind`; readers in `crates/server/src/tenancy.rs` and `crates/server/src/api.rs`.
        Why later: task files and the run input still read them.
        When: after the new Artifacts page has shipped in one release.
reason: Two copies of every file's details can drift apart.
```

Rules the tool keeps:

- A run proposes at most three tasks. If you found more, propose the three that matter most and name the rest in your handover.
- A title that is already proposed, or that a person dismissed before, is not filed again. The tool tells you; carry on, and do not reword the title to get it through.

A reviewer still lists non-blocking findings under "Follow-ups" in the review, as the run contract says. Propose the ones worth their own task as well.

If you leave no debt, propose nothing. Only propose what is true: three precise proposals are worth more than ten vague ones.