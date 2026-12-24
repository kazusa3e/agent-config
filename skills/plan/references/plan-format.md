# Plan Format

Use the structure below. Order work items by dependency. Locate changes by file path and function, configuration key, or section name rather than fragile line numbers.

```markdown
# <Plan Title>

## Confirmed Requirements
- Goal
- Scope and non-goals
- Success criteria

## Approach and Decisions
- Chosen approach and reasons
- Alternatives worth remembering and why they were rejected
- Key agreements implementation depends on

## Work Items

### 1. <Work Item>
- Goal:
- Change locations: files, functions or sections, and what to add, modify, or remove
- Linkages: callers, configuration, data, or generated artifacts that must change together
- Verification: concrete commands or checks
- Done when: observable results

## Open Items and Validation
- Unresolved matters, their impact, and how to resolve or verify them
- Agreed defaults only; explicitly state when none exist
```

For complex cross-item linkages, add an index rather than duplicating each work item's contents.

# Example

This is a fictional project. Its paths and interfaces illustrate the format; they do not describe the current repository. Verification commands are planned checks, not claims that they have run.

# Add --limit to Task Listing

## Confirmed Requirements

- Add `--limit N` to the existing `list` subcommand, displaying the first N tasks after sorting.
- Preserve existing behavior when omitted.
- N must be a positive integer; invalid input reports an error and exits nonzero.
- Do not change filtering, sorting, or the storage format.
- Success criteria: correct limits, compatibility with existing calls, and no silently accepted invalid arguments.

## Approach and Decisions

- Validate the argument at the CLI entry point, pass `limit` to the task query function, and truncate after existing filtering and sorting.
- Do not truncate in the rendering layer; query semantics do not belong in presentation.
- Add no configuration setting; specify the limit per invocation.

## Work Items

### 1. Support Query Limits

- Goal: accept an optional limit in the query function without changing default behavior.
- Change locations:
  - `src/taskcli/tasks.py`: modify `list_tasks`.
  - `tests/test_tasks.py`: add default-behavior, limit, and boundary tests.
- Linkages: preserve the filtering and sorting order; the next item passes the limit from the CLI.
- Verification:
  ```bash
  python -m unittest tests.test_tasks
  ```
- Done when: defaults are unchanged, limiting happens after sorting, and fewer than N matches returns all matching tasks.

### 2. Connect the CLI Argument

- Goal: accept `--limit N` on `list` and clearly report invalid values.
- Change locations:
  - `src/taskcli/cli.py`: modify the `list` argument definition and the call to `list_tasks`.
  - `tests/test_cli.py`: add argument-parsing and output tests.
- Linkages: depends on work item 1; pass the query parameter without changing output or data-file formats.
- Verification:
  ```bash
  python -m unittest tests.test_tasks tests.test_cli
  ```
- Done when: omission remains compatible, positive limits work, and zero, negative, and noninteger values report errors.

## Open Items and Validation

- No blocking open items.
- During implementation, verify that the new cases and existing tests all pass.
