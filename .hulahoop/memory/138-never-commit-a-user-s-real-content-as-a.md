# Never commit a user's real content as a test fixture; invent text with the same shape

project decision

Reza (PR #189): an example attached to a task (a screenshot of someone's Lumi answer, their task keys, workspace names, commit ids) is not ours to share. A test case built from it keeps only the shape (structure, escapes, line breaks) with invented content and made-up keys like EX-3. This overrides an issue that says "use it as recorded".
