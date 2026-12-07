# `comments.pinned` is never cleared: pinned + author_type identifies a question or blocked reason for good

project fact

Every writer that passes pinned=true blocks the task right after: an agent's question (engine/runner_api.rs, author agent) and the server's reasons (runner_api.rs, failed_turn.rs, repo_choice.rs, author server). The comment's own `pinned` column stays 1 after the answer, unlike `issues.pinned_comment_id`. The answer is a human comment with body `Answer to "<question body>":\n\n<answer>` written in engine/gate.rs; on main e0dab96+ nothing else links it to its question. Activity.tsx is 475 lines (limit 500), so new thread UI needs a new file.
