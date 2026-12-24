---
name: vault
description: Retrieve and maintain personal records, tasks, and plans in the note vault.
---

# Vault

Locate the vault through the WIKI_DIR environment variable, then read its root AGENTS.md and follow its rules. If the variable, directory, or rules file is unavailable, report the blocker rather than guessing a location.

Search and read notes relevant to the request; avoid loading the entire vault.

Write only when the user asks to save or update records, following the vault's rules. A lookup alone is not a request to record or modify anything.
