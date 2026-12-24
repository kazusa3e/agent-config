---
name: roadmap
description: Turn a goal and current state into a phased roadmap through interviews and backward decomposition, with actionable prerequisites, learning resources, and deadline checks. Do not implement.
compatibility: Requires the grilling skill.
---

# Roadmap

Produce a roadmap, not an implementation. Work through goal, current state, and decomposition in order; start the next phase only after explicit confirmation of the previous one. Reuse what the user has already explicitly confirmed. Execution belongs to a separate request.

## Phase 1: Goal

Use `grilling` to establish verifiable success criteria, deadline and hard constraints if any, and why the goal matters. Turn vague goals into checkable outcomes. Summarize and wait for explicit confirmation.

## Phase 2: Current State

Use `grilling` to establish relevant existing work, skills, resources, constraints, and available time. Capture facts rather than intentions: this baseline determines where decomposition stops. Summarize and wait for explicit confirmation.

## Phase 3: Backward Decomposition

Starting at the goal, recursively ask what prerequisites each node needs. Stop at prerequisites already satisfied by the confirmed baseline, or directly executable actions with observable completion criteria. Mark satisfied nodes with ✅ in the decomposition and exclude them from scheduled work; ask the user only about doubtful judgments.

If missing information or granularity limits prevent an actionable leaf, mark a milestone as needing further decomposition and state what is missing. Do not disguise abstractions such as "understand X" as executable tasks.

For knowledge or skill gaps, use acquire → practice → verify: name one or two suitable materials, an exercise or project that requires active use, and an artifact or test tied to the parent outcome. Research uncertain resources rather than inventing titles or links.

Group long prerequisite lists for clarity without dropping required work. Reference shared prerequisites instead of scheduling them twice, and place prerequisites before dependents. Distinguish required from optional work, and dependencies from opportunities to work in parallel; being off the critical path does not make a task optional.

### Estimate and Write

Label leaf effort S/M/L and estimate coarse spans from the confirmed availability and dependencies. Distinguish total effort from elapsed time; parallelizable work is not free or necessarily simultaneous. State assumptions, use spans rather than task calendar dates, and identify uncertainty from unresolved milestones.

Compare the span with the deadline. If it exceeds the deadline, state that and propose scope cuts without changing the goal yourself. Ask once whether the estimates feel realistic, not once per task.

Follow [the roadmap format and example](references/roadmap-format.md). Ask where to save if the user has not specified, then write the Markdown file and report its location. This skill ends at roadmap delivery; do not start execution.
