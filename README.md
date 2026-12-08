# Context Docs

**Keep decisions, current work and next steps in your project.**

Context Docs gives Codex and Claude Code reusable instructions for saving
decisions, blockers, and next steps in project Markdown so a fresh session can
pick up the work.

[Get started](#get-started)

![A robot agent writes in a giant notebook labeled Project Context and says, “Dear diary, we chose SQLite. See below for why.”](assets/context-docs-overview.png)

[Website](https://context-docs.com/) · [See an example](#what-you-get) · [User guide](docs/getting-started.md) · [Evidence](docs/evaluation-results.md) · [Contribute](CONTRIBUTING.md)

Start with one note or use your existing PRD, design, and task files. Review
the agent's updates as you work, then ask your next session to read the saved
notes.

**Status: experimental prerelease for core skill v0.2.12.**
v0.2.12 folds explicit adoption into `context-docs` and retires
the separate adoption skill. Explicit adoption passed scoped Codex CLI and
Claude Code fixture checks. Use the [single-skill installation](docs/releases/v0.2.12.md#install-v0212)
to try the prerelease.
[Verification](docs/project-context.md#simplification-checks) ·
[Changelog](CHANGELOG.md#context-docs-0212)
The [scoped technical beta](docs/technical-beta.md) covers project-scoped
core installation, shared Markdown maintenance, and fresh-session handoff
on the tested macOS arm64 routes. Adoption and opt-in Markdown ticket
guidance remain experimental. See the [bundle notes](docs/releases/v0.2.11.md).
The [v0.2.9 release](docs/releases/v0.2.9.md) retired optional JSONL
event capture. See the [upgrade note](docs/getting-started.md#older-jsonl-journal-setups)
for existing records.
The [v0.2.8 release notes](docs/releases/v0.2.8.md) retain the earlier changes.
The [v0.2.7 release notes](docs/releases/v0.2.7.md) cover a narrow instruction
simplification and qualified checks.
The Codex candidate report's automatic-loading confirmation remains unverified;
Claude instruction events support loading in its checked sessions only.
The [v0.2.6 release notes](docs/releases/v0.2.6.md) cover metadata filtering,
portable references and qualified synthetic checks. The earlier candidate’s
unlinked-note coverage gap remains; the separate installed check names the note
explicitly. See [results and qualifications](docs/evaluation-results.md#more-recent-studies).
Publication and installation are separate actions. See [release history](docs/releases/README.md) for earlier
versions, feature boundaries and retained evidence.
For Codex and Claude Code · Experimental Grok Build support · Experimental Antigravity support · Plain Markdown · [MIT licensed](LICENSE)

## What you get

You should not have to invent a documentation system before you can preserve your
work. Context Docs gives your agent instructions to:

- **Save what matters:** decisions and their reasons, current work, blockers and next steps.
- **Keep it useful:** update stale sections, consolidate repetition and distinguish facts from proposals.
- **Fit your project:** use existing documents and choose content for their audience.
- **Help the next session start:** make the context discoverable from the README or documentation index,
  with the goal, blockers and next action easy to find.

For example, after working on an export feature, your project context might contain:

```markdown
## Current work
CSV export is implemented; empty-input behavior still needs testing.

## Decision (maintainer-approved)
Keep the existing export API to preserve compatibility.

## Next step
Test empty input before calling the feature complete.
```

*Illustrative content, not a required template.* The agent should derive entries
from your actual work and evidence. You review the changes; the next session
reads the saved context. See a fuller [before-and-after example](examples/maintenance.md).

Explore the [worked examples](https://context-docs.com/examples/): the
[Reading Queue walkthrough](https://context-docs.com/examples/reading-queue/) teaches
the full workflow; separate [Codex → Claude Code](https://context-docs.com/examples/switching-codex-claude/)
and [Claude Code → Codex](https://context-docs.com/examples/switching-claude-codex/)
cases show how to hand off the same project through saved Markdown.

## Get started

For a project that already has a Context Docs rule, use the [technical beta
setup and invocation guide](docs/technical-beta.md).

Install [core 0.2.12](docs/releases/v0.2.12.md#install-v0212) in the project you
want to maintain. Already installed? Skip to [Use it](#use-it). The installation
examples below cover the earlier **v0.2.11** bundle with core **0.2.11** and
adoption **0.1.18**.

### Install in Codex

Ask Codex:

```text
Use $skill-installer to install both skills from jaredchu/context-docs
at the published tag v0.2.11:
- skills/context-docs
- skills/adopt-context-docs
Install them together in ~/.agents/skills/.
Preserve existing installations and local customizations; report version
mismatches before upgrading. Report the installed VERSION values:
context-docs 0.2.11 and adopt-context-docs 0.1.18.
```

[Manual installation and project-only setup →](docs/getting-started.md#install-in-codex)

### Install in Claude Code

For a first installation, run these commands in a terminal:

```sh
(
  skills_dir="$HOME/.claude/skills"
  core="$skills_dir/context-docs"
  adoption="$skills_dir/adopt-context-docs"
  for target in "$core" "$adoption"; do
    if [ -e "$target" ] || [ -L "$target" ]; then
      printf 'Skill already exists: %s\n' "$target" >&2
      exit 1
    fi
  done

  source_dir=$(mktemp -d "${TMPDIR:-/tmp}/context-docs.XXXXXX") || exit 1
  new_core=
  new_adoption=
  cleanup() {
    rm -rf -- "$source_dir"
    [ -z "$new_adoption" ] || rm -rf -- "$new_adoption"
    [ -z "$new_core" ] || rm -rf -- "$new_core"
  }
  trap cleanup EXIT
  trap 'exit 1' HUP INT TERM

  git clone --depth 1 --branch v0.2.11 https://github.com/jaredchu/context-docs.git "$source_dir" || exit 1
  mkdir -p "$skills_dir" || exit 1
  mkdir "$core" || exit 1
  new_core=$core
  mkdir "$adoption" || exit 1
  new_adoption=$adoption

  cp -R "$source_dir/skills/context-docs/." "$core/" &&
  cp -R "$source_dir/skills/adopt-context-docs/." "$adoption/" &&
  cat "$core/VERSION" "$adoption/VERSION" || exit 1
  new_core= new_adoption=
)
```

If either skill is already installed, [review the upgrade guidance](docs/getting-started.md#upgrading)
before copying files. [Project-only setup and instruction loading →](docs/getting-started.md#install-in-claude-code)
The command stops if either skill already exists and removes its temporary
checkout. Expect `0.2.11` followed by `0.1.18`.

### Install in Grok Build (experimental)

Install and sign in to [Grok Build](https://x.ai/build). Run `grok inspect`
from the root of an already trusted project to check for both skills. For a
new folder you trust, `grok --trust inspect` saves folder trust and lists what
Grok discovers. Folder trust enables discovery of project skills and loading
of `AGENTS.md`. For a first project installation, use the command below.

```sh
(
  skills_dir=.grok/skills
  for skill in context-docs adopt-context-docs; do
    target="$skills_dir/$skill"
    if [ -e "$target" ] || [ -L "$target" ]; then
      printf 'Skill already exists: %s\n' "$target" >&2
      exit 1
    fi
  done
  source_dir=$(mktemp -d "${TMPDIR:-/tmp}/context-docs.XXXXXX") || exit 1
  trap 'rm -rf -- "$source_dir"' EXIT
  git clone --depth 1 --branch v0.2.11 https://github.com/jaredchu/context-docs.git "$source_dir" &&
  mkdir -p "$skills_dir" &&
  cp -R "$source_dir/skills/context-docs" "$source_dir/skills/adopt-context-docs" "$skills_dir/" &&
  cat "$skills_dir/context-docs/VERSION" "$skills_dir/adopt-context-docs/VERSION"
)
```

Expect `0.2.11` followed by `0.1.18`. Start `grok` in the target project
and run `/adopt-context-docs`. One synthetic headless check covered explicit
adoption and a read-only resume. Interactive slash commands, automatic skill
selection, ongoing maintenance, and repeatability remain untested.
[Grok Build setup, evidence and troubleshooting →](docs/getting-started.md#grok-build-experimental)

<a id="install-in-cursor-cli-experimental"></a>
<a id="install-in-cursor-experimental"></a>
Grok Build replaced Cursor in the current setup. [Earlier Cursor guidance](docs/getting-started.md#previous-cursor-support)

<a id="install-in-antigravity-provisional"></a>
### Install in Antigravity (experimental)

**Experimental Antigravity support, validated through CLI; App and IDE not separately tested.**
Bounded CLI results retain completion, loading and final-answer limitations.
The unchanged v0.2.7 bundle was checked
in project `.agents/skills/`. A denied-shell control and a later scoped attempt
completed adoption. The [longer-timeout follow-up](evals/antigravity/2026-11-17-long-timeout/README.md)
retains task and loading limits alongside the [earlier scoped outcomes](evals/antigravity/2026-11-17-scoped-rerun/README.md)
and preserved [original trial](evals/antigravity/2026-11-17/README.md).

From the root of your target project, for a first installation:

```sh
(
  skills_dir=.agents/skills
  core="$skills_dir/context-docs"
  adoption="$skills_dir/adopt-context-docs"
  for target in "$core" "$adoption"; do
    if [ -e "$target" ] || [ -L "$target" ]; then
      printf 'Skill already exists: %s\n' "$target" >&2
      exit 1
    fi
  done

  source_dir=$(mktemp -d "${TMPDIR:-/tmp}/context-docs.XXXXXX") || exit 1
  new_core=
  new_adoption=
  cleanup() {
    rm -rf -- "$source_dir"
    [ -z "$new_adoption" ] || rm -rf -- "$new_adoption"
    [ -z "$new_core" ] || rm -rf -- "$new_core"
  }
  trap cleanup EXIT
  trap 'exit 1' HUP INT TERM

  git clone --depth 1 --branch v0.2.11 https://github.com/jaredchu/context-docs.git "$source_dir" || exit 1
  mkdir -p "$skills_dir" || exit 1
  mkdir "$core" || exit 1
  new_core=$core
  mkdir "$adoption" || exit 1
  new_adoption=$adoption

  cp -R "$source_dir/skills/context-docs/." "$core/" &&
  cp -R "$source_dir/skills/adopt-context-docs/." "$adoption/" &&
  cat "$core/VERSION" "$adoption/VERSION" || exit 1
  new_core= new_adoption=
)
```

The command preserves existing skill folders and symlinks and removes its
temporary checkout. Expect `0.2.11` followed by `0.1.18`. For existing copies,
follow the [upgrade steps](docs/getting-started.md#upgrading).
[Antigravity setup, evidence and limits →](docs/getting-started.md#antigravity-experimental)

## Use it

### 1. Set up your project

Open your project in your coding agent. With the published v0.2.11 bundle,
invoke its adoption skill:

| Codex | Claude Code | Grok Build (experimental) | Antigravity (experimental) |
| --- | --- | --- | --- |
| `$adopt-context-docs` | `/adopt-context-docs` | `/adopt-context-docs` | `/adopt-context-docs` |

Adoption applies the context workflow and adds or reuses a maintenance rule in
the project instructions your agent loads. It preserves equivalent existing
rules and the project’s documentation layout, and reports when it cannot
confirm instruction loading.

Core 0.2.12 includes explicit adoption.
Ask `Adopt $context-docs` in Codex. In Claude Code, ask it to read the installed
`context-docs/SKILL.md` and adopt Context Docs in this project. Explicit
adoption adds one maintenance rule and one context entry-point line without a
dated marker, and preserves existing markers. Audits and ordinary
initialization do not add project instructions. Grok Build and Antigravity
keep the published route above. Installation and upgrade alone do not rewrite
existing project setups.

If setup or saved context seems wrong, use the
[read-only troubleshooting prompt](docs/getting-started.md#troubleshoot-setup-and-saved-context).

### 2. Save decisions, current work and next steps

Once adopted, the project's loaded maintenance rule guides the agent to update
context after meaningful changes during normal work. You do not need to name
Context Docs in every prompt. Check that the rule is loaded and review the updates.
If an update is missed, or you want one explicitly, ask:

```text
Update this project's context from the work we just completed.
Preserve decisions and their reasons, current work, blockers and next steps.
```

Review the resulting diff. Updates keep the goal, blockers and next action
findable, and an existing status overview keeps its format. The candidate source
creates no separate progress view; see [progress in Markdown](docs/getting-started.md#progress-in-markdown).
You do not need to keep a session diary or log every
interaction. For shared Git context, include relevant context changes alongside
code in your already-authorized commit/transfer workflow, and confirm the other
checkout has those files before resuming. For ignored local-only context, use
your existing private transfer/backup procedure; it does not travel with a clone.

If work accumulated outside the current session, use the same skill
to refresh context against current evidence:

```text
Use context-docs to refresh this project's context against current project evidence.
```

This uses existing maintenance guidance; no new skill or re-adoption is needed.
See the [refresh guidance and focused check](docs/getting-started.md#refresh-after-outside-work).
To inspect documentation without changing it, ask:

```text
Use context-docs to audit this project's context documents without editing files.
```

### 3. Resume with the saved context

Start a new session with:

```text
Read this project's context entry point and its relevant linked documents.
Use the recorded decisions, current work and next steps to continue with the next task.
```

Find the entry point in your README, documentation index, or the entry-point
line beside the maintenance rule (an older adoption marker’s `Entry point:`
field). Explicitly
ask the agent to read it: a saved file alone does not ensure that a new session
loads it. To check what a new session takes from the saved note, use the optional
[read-only verification prompt](docs/getting-started.md#verify-a-resumed-session).
[More usage examples and setup details →](docs/getting-started.md#use-it)

This also applies when switching between Codex and Claude Code. Save and review
context before switching, open the same code and notes in the receiving client,
and confirm its maintenance instructions load. See the
[direction-specific walkthroughs](https://context-docs.com/examples/) and their
[observed checks and limits](docs/switching-agents-examples.md).

## Skills

| Skill | When to use it |
| --- | --- |
| [context-docs](skills/context-docs/SKILL.md) | Create, maintain, audit or explicitly adopt project context. |
| [adopt-context-docs](https://github.com/jaredchu/context-docs/blob/v0.2.11/skills/adopt-context-docs/SKILL.md) (v0.2.11 and earlier) | Set up the workflow and ongoing maintenance rule in a project. Requires the sibling core skill. See [upgrading](docs/getting-started.md#upgrading) for retirement in v0.2.12. |

Ordinary maintenance requires no background service, cloud account or runtime
dependency. The agent works during active sessions; this is not automatic
conversation capture or unlimited memory. Your project keeps ordinary, reviewable files.

## Quality and limits

The goal is useful, accurate context with less effort for people who lack an
established workflow. The project has packaging checks and recorded agent
studies, including failures and reviewer disagreements. Those studies do not yet
establish effort savings for the intended users or a skill-specific correctness
advantage. Comparisons with competent
ordinary maintenance are quality diagnostics, not a requirement to beat experts.

The skill guides an agent; it cannot guarantee factual correctness or complete
preservation, and it cannot prevent concurrent editing conflicts. Review
consequential claims and edits. It provides no automatic scheduler and grants no
permission to publish documents or change other systems. Native integration
remains experimental. The [Grok Build CLI check](evals/grok-build/2026-12-01/README.md)
and [Antigravity CLI checks](docs/getting-started.md#antigravity-experimental)
cover specific versions and workflows.

[Results, methods and limitations →](docs/evaluation-results.md)

## Explore

- [Who Context Docs fits and how it compares](docs/context-management-comparison.md) · [Live comparison](https://context-docs.com/compare/)
- [Installation and usage](docs/getting-started.md) · [Release history](docs/releases/README.md) · [Changelog](CHANGELOG.md)
- [Context standard](skills/context-docs/references/standard.md) · [Context template](skills/context-docs/assets/project-context.md) · [Decision template](skills/context-docs/assets/decision-record.md)
- [Contributing](CONTRIBUTING.md) · [Case and review templates](evals/external-validation/README.md)
- [Evaluation scenarios](evals/README.md) · [This project’s context](docs/project-context.md)

## Credits and license

Created and maintained by [Jared Chu](https://github.com/jaredchu), with
[OpenAI Codex](https://github.com/codex) and Claude contributing implementation,
documentation and evaluations. Codex led the initial AI development.
See the [contributor guide](CONTRIBUTING.md).

Released under the [MIT license](LICENSE).
