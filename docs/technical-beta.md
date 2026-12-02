# Context Docs technical beta

The v0.2.10 bundle is a GitHub prerelease. The technical beta covers the core
skill's project-scoped installation, shared Markdown maintenance, and
read-only continuation in a fresh session of the same client. It applies to
projects with an existing Context Docs maintenance rule and context entry
point. [Release notes](releases/v0.2.10.md)

## Tested configurations

Both routes ran on macOS 27.2.1 arm64 with core 0.2.10 from tag `v0.2.10`,
commit `b949397205d8b6435c5fc4e69078d49ebc2c854c`.

| Client and invocation | Programmatic verification |
| --- | --- |
| Codex CLI `0.171.0-alpha.13.2` with `$context-docs` | Fresh `codex exec` sessions used the `workspace-write` sandbox for maintenance and `read-only` for resumption. The request was `gpt-6.2-sol` at medium effort. Both traces showed the installed project skill being read. The responding model was unverified. |
| Claude Code `2.1.332` with a prompt to read the project skill file | Fresh headless sessions reported `claude-opus-5-5` at requested medium effort. Both read the installed skill using the Read tool. The project-only runs used `dontAsk` with Edit and Write limited to the fixture's two authorized paths during maintenance. The resumption tool set excluded Edit and Write. |

## Install the pinned core skill

Use a Git project where `AGENTS.md` in Codex or `CLAUDE.md` in Claude Code
already points to your shared context. Use your existing client login. Clone
the [v0.2.10 bundle](https://github.com/jaredchu/context-docs/releases/tag/v0.2.10)
into a separate directory and verify its commit.

```sh
git clone --depth 1 --branch v0.2.10 https://github.com/jaredchu/context-docs.git context-docs-beta-package
git -C context-docs-beta-package rev-parse HEAD
```

Expect `b949397205d8b6435c5fc4e69078d49ebc2c854c`. Copy the entire
`context-docs-beta-package/skills/context-docs` folder into your project's
client skill directory below. Keep one installation scope per client. Check
that the installed `VERSION` is `0.2.10`. For an existing copy, follow the
[upgrade guide](getting-started.md#upgrading) before replacing any files.

| Client | Installed skill file |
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

The two verified routes installed all ten core files from the pinned package
into disposable checkouts of an equivalent synthetic Markdown project. The
maintenance sessions changed only the two allowed Markdown files, preserved
source links and the open blocker, and recorded an actionable next step. Fresh
sessions recovered the decision, blocker, and next action. File inventories,
staged entries, and HEAD matched before and after each read-only resumption.

The Claude `/context-docs` slash-command runs also completed the fixture tasks.
Their traces left the loaded skill location unverified. The direct-file
invocation above is the evidenced Claude route for this scope.

The results describe scripted native CLI sessions and one synthetic task per
route. Newcomer usability, setup assistance, automatic activation, and other
hosts are unmeasured in this trial. Read-only behavior with write tools enabled
was outside the checks. Adoption, ticket lifecycle operations,
local-only storage, upgrades, and cross-client or cross-machine handoff have
separate validation needs. Grok Build and Antigravity support is experimental.

Private run evidence ID `markdown-beta-programmatic-r1` · 2026-12-02.
