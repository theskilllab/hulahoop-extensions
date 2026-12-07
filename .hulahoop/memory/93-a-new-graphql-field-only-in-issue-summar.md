# A new GraphQL field only in ISSUE_SUMMARY_FIELDS never reaches the task panel

project gotcha

apps/desktop/src/screens/Tasks.tsx:189 keeps only `detail.issue`, and useIssueDetail -> loadIssueDetail queries ISSUE_DETAIL_FIELDS (api.ts), so a field added to ISSUE_SUMMARY_FIELDS alone renders as undefined in IssueDetail (board lists poll it every few seconds, detail does not). Vitest tests pass because they render IssueDetail with a hand-made Issue object; `just check-ui` only rejects unknown fields, never missing ones. New panel fields go in ISSUE_DETAIL_FIELDS.
