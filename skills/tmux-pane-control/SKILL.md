---
name: tmux-pane-control
description: Inspect other panes in the current tmux window and send text or keys at the user's request.
compatibility: Requires tmux and an active session with TMUX and TMUX_PANE set.
---

# Tmux Pane Control

Use `scripts/tmux-pane` relative to this skill's directory. Operate only on other panes in the current window; do not manage panes or window layouts.

```bash
scripts/tmux-pane list
scripts/tmux-pane capture <pane> [start-line]
scripts/tmux-pane send <pane> <literal-text>
scripts/tmux-pane key <pane> <tmux-key>...
```

Listing and capturing panes are allowed; send text or keys only at the user's explicit request.

Use the cycle `capture → send or key → capture` for each interaction step. Inspect the target before every input, then verify the text, formatting, and program state afterward; stop on unexpected results. Never chain `send`/`key` calls without an intervening capture and inspection, including between `send` and `key Enter`.

`send` transmits literal text without appending Enter. When the user requests submission, use `key <pane> Enter`.

If the interface state or next action is unclear, ask the user rather than guessing.
