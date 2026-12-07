# The primary workspace is the oldest by created_at; a test's extra workspace must be dated after seed_local's

project gotcha

WorkspaceService::primary is `order by created_at, id limit 1`, and person tools without `workspace` read it. A test fixture that inserts a second (foreign) workspace with a back-dated created_at (e.g. now - 30s) makes that foreign one primary, so every default-workspace call fails with "you are not a member of workspace …". Date the extra workspace after seed_local (e.g. now + 1 min).
