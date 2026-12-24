# Roadmap Format

Use four sections in this order. Show the prerequisite structure separately from execution order; shared references do not create extra tasks. Mark optional work explicitly and keep it separate from required-work estimates.

```markdown
# <Roadmap Title>

## Goal
- Verifiable success criteria, deadline if any, and motivation
- Confirmed starting point, resources, constraints, and available time

## Decomposition
- Goal and its prerequisites as an indented outline
- Satisfied prerequisites marked ✅, with their baseline evidence
- Shared prerequisites referenced rather than duplicated
- Unresolved milestones marked as needing further decomposition, with missing information

## Roadmap
### Phase 1: <Outcome>
- Prerequisites for this phase
- Actionable tasks with S/M/L effort labels and completion criteria
- Named materials for learning tasks
- Required/optional status and dependency/parallel relationships

## Estimate and Deadline Check
- Assumptions, effort and approximate span per phase
- Total required effort, optional effort, and elapsed span vs. deadline
- Scope-cut candidates if over deadline, and unresolved estimation risks
```

Use S/M/L as coarse effort labels: S is less than half a working day, M roughly one to several working days, and L roughly a week or more. These are effort, not calendar duration; explain the assumed availability. Add approximate hours when helpful. Do not assign a confident completion span to unresolved milestones.

# Example

The scenario and estimates below are fictional, not observations about the user or current repository. The named Python materials are real official documentation; the suggested learning times are estimates, not validated course durations. No code or verification was executed to produce this example.

# Build a Small CSV Category Counter

## Goal

- Within two weeks, independently produce a Python command-line program that accepts a CSV file path and prints category counts sorted by category.
- Success criteria: normal data and a header-only empty CSV work; a missing `category` column and a nonexistent file produce clear errors; four automated checks cover these cases.
- Motivation: turn familiar Python syntax into a small, verifiable tool.
- Confirmed starting point: understands variables, loops, dictionaries, functions, basic exception handling, and command-line arguments; has run Python scripts, but has not practiced file handling, CSV parsing, or automated tests.
- Resources: Python and a local editor; public documentation; synthetic data only.
- Availability: four focused hours per week, eight hours before the deadline.

## Decomposition

- Goal: a working and tested CSV category counter
  - R0: basic Python and command-line use ✅ — supported by the confirmed baseline
  - R1: file handling
    - R1a: acquire file-reading basics
    - R1b: practice reading files and handling missing paths; needs R1a
    - R1c: verify normal and missing-file behavior; needs R1b
  - R2: CSV category counting; needs R1 (shared reference)
    - R2a: acquire CSV reader basics
    - R2b: practice counting and sorting categories; needs R2a and R1
    - R2c: verify normal, empty, and missing-column cases; needs R2b
  - R3: automated checks
    - R3a: acquire unittest basics; may begin independently of R2
    - R3b: write four checks; needs R3a and R2
    - R3c: verify the checks detect an incorrect result; needs R3b
  - R4: integrate the command-line entry and demonstrate acceptance; needs R2 and R3
    - R4a: connect the command-line entry
    - R4b: demonstrate the four acceptance cases; needs R4a
  - O1: optional custom-delimiter support; needs R4, not needed for the goal

## Roadmap

### Phase 1: Read Files Reliably

Prerequisites: R0, already satisfied; do not schedule it again.

- R1a — S, about 0.5h: read the file-reading section of [Python Tutorial: Input and Output](https://docs.python.org/3/tutorial/inputoutput.html). Done when a short explanation identifies how to open, read, and close a text file.
- R1b — S, about 0.5h: read a synthetic text file and handle a nonexistent path using the already-known exception mechanism. Done when the normal result and clear error can be demonstrated.
- R1c — S, about 0.5h: verify both file cases without referring back to a copied solution. Done when the results and why they occur can be explained.

### Phase 2: Count Categories and Check Results

R2 work needs R1. R3a can be studied earlier or interleaved, but R3b and R3c need the working counter. All are required, including the independently startable learning task.

- R2a — S, about 0.5h: read `DictReader` in [Python: csv — CSV File Reading and Writing](https://docs.python.org/3/library/csv.html). Done when a row can be read by its column name.
- R2b — S, about 1h: implement counts by category and sorted output using synthetic CSV data. Done when repeated categories are combined and the `category` header is checked.
- R2c — S, about 0.5h: demonstrate normal data, a header-only empty CSV, and missing-column outcomes. Done when each matches the goal's stated behavior.
- R3a — S, about 0.5h: read the basic example in [Python: unittest — Unit Testing Framework](https://docs.python.org/3/library/unittest.html). Done when a passing and failing assertion can be explained.
- R3b — S, about 1h: write checks for normal counts, a header-only empty CSV, a missing column, and a nonexistent file. Done when each checks the intended result or error rather than merely running the program.
- R3c — S, about 0.5h: run the four checks, temporarily alter an expected count to observe a failure, then restore it. Done when the correct checks pass and a deliberately wrong expectation fails.

### Phase 3: Integrate and Demonstrate

Prerequisites: R2 and R3.

- R4a — S, about 0.5h: connect the file-path argument, counting, sorted output, and error reporting into one command-line entry. Done when the tool accepts a supplied path without changing its behavior between cases.
- R4b — S, about 0.5h: run the automated checks and independently demonstrate all four acceptance cases. Done when the program and results can be explained without relying on a copied implementation.
- O1 — Optional, S, about 0.5h: use the `delimiter` option documented in [Python: csv](https://docs.python.org/3/library/csv.html) to support a custom separator. Done when a semicolon-separated sample works without breaking the required comma-separated cases.

## Estimate and Deadline Check

- Phase 1: about 1.5h required effort.
- Phase 2: about 4h required effort; R3a is independently startable, not optional.
- Phase 3: about 1h required effort plus 0.5h optional.
- Total: about 6.5h required, or 7h including O1. At four hours per week, allow roughly 1.5–2 weeks; independent tasks still consume the same person's time.
- The two-week budget is eight hours, leaving about 1.5h of slack for the required route. This is plausible under the stated baseline, not guaranteed.
- If availability falls, remove O1 first. Do not silently remove required error handling or tests; if the required route no longer fits, agree on a different scope or deadline.
- Main estimation risk: less familiarity with basic Python than the confirmed starting point. A failed file-handling exercise should trigger reassessment rather than a false completion mark.
