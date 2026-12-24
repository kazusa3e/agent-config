---
name: commit
description: Organize relevant changes and create Git commits when the user requests a commit.
---

# Commit

1. Inspect the working tree and staging area to understand the relevant changes; read untracked files before including them. If there are no relevant changes, explain and stop.

2. Determine the commit scope from the user's request. Include only in-scope changes and preserve out-of-scope edits and staging. Ask when the scope is unclear.

3. Organize commits by logical purpose without mixing unrelated changes. Honor any scope or commit count specified by the user.

4. Use an explicitly provided commit message unchanged. Otherwise follow the repository's conventions, falling back to Conventional Commits if none are established. Keep messages concise and accurately summarize the changes; use a subject line only by default.

5. Review the final contents before committing. Confirm success, then report each commit's hash and message.
