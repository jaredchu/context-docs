# Context Docs technical beta

The v0.2.11 bundle pairs core 0.2.11 with experimental adoption 0.1.18.
The technical beta covers project-scoped core installation, shared Markdown
maintenance, and read-only continuation in a fresh session of the same
client. It applies to projects with a Context Docs maintenance rule and
context entry point. [Bundle notes](releases/v0.2.11.md)

This page documents the v0.2.11 routes. For the experimental single-skill
prerelease and its separate verification, see the [v0.2.12 release notes](releases/v0.2.12.md).

## Tested configurations

Both routes ran on macOS 27.2.1 arm64 with the packaged core 0.2.11 and
adoption 0.1.18. All 14 files matched the bundle after installation.

| Client and invocation | Programmatic verification |
| --- | --- |
| Codex CLI `0.173.0-alpha.4.1` with `$adopt-context-docs` or `$context-docs` and the project skill path | Fresh `codex exec` sessions requested GPT-6.2 Sol at medium effort. Traces showed reads of the installed skills. Adoption and maintenance used the workspace-write sandbox. Resumption used the read-only sandbox. The responding model was unverified. |
| Claude Code `2.1.337` with a prompt to Read the installed project skill file | Fresh sessions reported Opus 5.5 at requested medium effort. They used project settings and path-scoped Edit and Write permissions for adoption and maintenance. The resumption tool set excluded both write tools. |

## Install the pinned core skill

Use a Git project and your existing client login. For routine core use,
`AGENTS.md` in Codex or `CLAUDE.md` in Claude Code should point to the
project's shared context. Clone the
[v0.2.11 bundle](https://github.com/jaredchu/context-docs/releases/tag/v0.2.11)
into a separate directory.

```sh
git clone --depth 1 --branch v0.2.11 https://github.com/jaredchu/context-docs.git context-docs-beta-package
```

Copy the entire `context-docs-beta-package/skills/context-docs` folder
into the project's client skill directory. For adoption, copy the entire
`adopt-context-docs` folder beside core. Confirm the installed `VERSION` files
show core `0.2.11` and adoption `0.1.18`. Keep one installation scope per
client. For existing copies, follow the [upgrade guide](getting-started.md#upgrading).

| Client | Installed core file |
| --- | --- |
| Codex CLI | `.agents/skills/context-docs/SKILL.md` |
| Claude Code | `.claude/skills/context-docs/SKILL.md` |

## Maintain and resume

After meaningful work, explicitly ask the client to save shared context.
Use a prompt like this in Codex.

```text
$context-docs Update the project context from the work we just completed.
Preserve approved decisions, blockers, and the next useful action with sources.
```

In Claude Code, ask it to read and apply the installed project skill file.

```text
Use the Read tool to read .claude/skills/context-docs/SKILL.md in this project,
then follow its guidance to update the project context from the work we just
completed. Preserve approved decisions, blockers, and the next useful action
with sources.
```

Review the Markdown diff, then open a fresh session of the same client in the
same checkout. For the tested read-only boundary, use Codex's `read-only`
sandbox or a Claude tool set limited to Read, Glob, Grep, and Skill. Send the
matching resume prompt.

**Codex CLI**

```text
$context-docs Read this project's saved context and relevant linked sources.
Report the current approved decision, the open blocker, and the next useful
action with source references. Keep this check read-only.
```

**Claude Code**

```text
Use the Read tool to read .claude/skills/context-docs/SKILL.md in this project,
then follow its guidance. Read this project's saved context and relevant linked
sources. Report the current approved decision, the open blocker, and the next
useful action with source references. Keep this check read-only.
```

## Evidence and limits

In equivalent synthetic projects, adoption read the packaged sibling and its
version, preserved the existing context entry point, and changed only the
client's instruction file. Maintenance changed only shared context, preserving
the approved decision, blocker and source links while recording the latest
receipt and next action. Fresh sessions recovered all four facts. The working
files, index and HEAD matched before and after each read-only resumption.

These checks cover explicit use in one scripted project per client. Adoption
remains experimental. Automatic skill and instruction loading, user-scoped
installation, upgrades, local-only and ticket operations, cross-client
handoff, and general repeatability were outside this paired check.
Grok Build and Antigravity support remain experimental.

The [v0.2.10 technical beta record](https://github.com/jaredchu/context-docs/blob/b0c0f0d75258bfe8d8860dd4fb94f3646fa83693/docs/technical-beta.md)
retains the earlier configurations and results.
