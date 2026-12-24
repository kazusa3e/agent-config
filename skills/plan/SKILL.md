---
name: plan
description: Turn a requirement into a reviewable, handoff-ready implementation plan with work items, change locations, and verification; save it to a file only on request; do not implement.
compatibility: Requires the grilling skill.
---

# Plan

Produce a plan, not an implementation. Work through requirements, approach, and plan writing in order; start the next phase only after the user explicitly confirms the previous one. Reuse content already explicitly confirmed in the current conversation rather than repeating the process.

## Phase 1: Requirements

Use the `grilling` skill to clarify the problem, goal, users, scope boundaries, inputs and outputs, constraints, and success criteria.

Do not explore implementation code, discuss specific files or technical structure, or draft the plan. If a requirement question depends on checkable facts about current behavior, inspect the relevant code, documentation, or configuration to answer it, without expanding into a design or solution.

Summarize the requirements, scope, decisions with reasons, and open items in conversation. Wait for explicit confirmation.

## Phase 2: Approach

Explore the relevant code to verify the files, functions, and configuration or data touchpoints involved. Distinguish existing locations, proposed additions, and items still to verify.

Use `grilling` to discuss technical options, structure, trade-offs, risks, and what to reuse or add. If requirements prove infeasible, already satisfied, or in need of change, return to Phase 1 for confirmation rather than silently changing scope.

Summarize the chosen approach, important decisions, and rejected alternatives in conversation. Wait for explicit confirmation.

## Phase 3: Write the Plan

Follow [the plan format and example](references/plan-format.md). Decompose the confirmed approach into dependency-ordered work items with change locations, linkages, verification, and completion criteria.

Resolve planning blockers first; explicitly record matters that must be validated during implementation. Record only agreed defaults rather than inventing answers to unresolved questions.

Present the plan in conversation by default. Save it to a file only if the user requests it. Use the user's requested location, then the project's existing convention, then `<repo>/.local/plan/YYYY-MM-DD-<slug>.md`.

When delivering the plan, report the file location if saved, summarize any remaining open items, and ask the user to review it. The plan should be usable by another session or agent without this conversation.

Plan approval is not implementation authorization. This skill ends at plan delivery.
