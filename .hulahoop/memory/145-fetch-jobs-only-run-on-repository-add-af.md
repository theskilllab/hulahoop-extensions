# Fetch jobs only run on repository add, after a merge, or by hand; not on server start

project fact

A `fetch` runner job is queued when a repository is added or its url/base changes (gql.rs), after a merge (tenancy.rs `fetch_after_merge`), and when a project is left with one repository. Nothing fetches at startup. So anything recorded "at fetch" (like `seed_description`) does not reach existing repositories until their next merge: a change that must hold for the first run after an upgrade cannot rely on a fetch, and needs a migration backfill or a step at the start of the run.
