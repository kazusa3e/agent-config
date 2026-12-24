# Agent config

Manage skills and shared instructions per host and agent.

```sh
make check              # Validate configs and resource references
make apply HOST=arashi  # Generate out/ and install links
make diff HOST=arashi   # Compare out/ with the current repository target
```

By default, `agentsctl` selects `hosts/<short-hostname>.toml`. Use `HOST=name` to override it for `make apply` or `make diff`.

`make diff` compares the generated contents already in `out/` with the target generated from the current repository for the selected host. It includes skill transforms and combined instructions, and also works before the first `make apply`. It does not inspect the links in the home directory.

Applying a different `HOST` replaces the entire `out/` tree and removes symlinks pointing into `out/` that are no longer selected. `make apply` reports conflicts when a destination already contains a local file or unrelated link.

## Host configuration

Each agent in `hosts/<short-hostname>.toml` selects profiles from `profiles/`, optional host-specific skills, and Markdown files from `instructions/`.

```toml
[pi]
profiles = ["base"]
instructions = ["common.md"]
```

List filenames from `instructions/` in the order they should be combined. Omit `instructions` or use `[]` to skip installation and remove an existing instruction link if it points into `out/`.

Profiles define `[skills]` entries; a host can add or override skills with `[<agent>.skills]`. Entries use inline tables: `{}` selects the skill with its inherited or default settings, and `{ auto_invoke = false }` disables automatic invocation. Profiles are applied in order, then the host agent's `skills` table. A later entry can add a skill or override fields it sets, while omitted fields keep their inherited values.

```toml
# profiles/base.toml
[skills]
commit = {}
guideme = { auto_invoke = false }

# hosts/arashi.toml
[opencode]
profiles = ["base"]
instructions = ["common.md"]

[opencode.skills]
vault = { auto_invoke = false }
```

## Agent wiring


| Agent | Skill links → `out/<agent>/skills/<skill>` | Instructions → `out/<agent>/<prompt_file>` |
| --- | --- | --- |
| Pi | `~/.pi/agent/skills/<skill>` | `~/.pi/agent/APPEND_SYSTEM.md` |
| OpenCode | `~/.config/opencode/skills/<skill>` | `~/.config/opencode/AGENTS.md` |
| Claude Code | `~/.claude/skills/<skill>` | `~/.claude/CLAUDE.md` |
| Codex CLI | `~/.codex/skills/<skill>` | `~/.codex/AGENTS.md` |


`make apply` replaces a managed directory link at an agent's `skills/` path with individual skill links. Local skills can sit alongside those links if their names do not collide.

Keep `SKILL.md` inside each skill directory. A `SKILL.md` at the `skills/` root stops Pi and OpenCode from discovering skills below it.

Set `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=true` and `OPENCODE_DISABLE_CLAUDE_CODE_PROMPT=true` when launching OpenCode to keep its skills and instructions separate from Claude's.

After upgrading from an older `out/` layout, run `make apply` once. `make diff` compares the current generated output directly and does not translate historical layouts.
