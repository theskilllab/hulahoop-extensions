# GraphQL Project.prefix is now String!, derived by Project::key_prefix()

project fact

Project.prefix (crates/server/src/model.rs) is #[graphql(skip)]; gql.rs ComplexObject re-adds it as non-null String from Project::key_prefix() (stored prefix, else Engine::derive_prefix(&name)). Issue.projectPrefix, next_issue_key and mcp/person_tools.rs use it too; no migration. The desktop's Project.prefix type in api.ts is still string | null, so these fallbacks are now dead and droppable later: Misc.tsx:162 (project.prefix ?? "—") and Milestones.tsx:316. ProjectDialog reads project.prefix, so the edit sheet fills the derived prefix.
