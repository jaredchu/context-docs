# Installation and usage

[Back to Context Docs](../README.md) · [Evaluation evidence](evaluation-results.md) · [Release history](releases/README.md)

Freehand is the focus of Context Docs development and verification. Install
Context Docs v0.2.13, adopt it in a project, and let that project's rule guide
context updates after meaningful work. Other agents may work on a best-effort
basis. Their earlier instructions and evidence remain available below.

## Install in Freehand

1. Install [Freehand](https://github.com/microsoft/FreeHand) and configure
   a model. See the [first adoption check](project-context.md#maintenance-and-resumption-comparison)
   and [upgrade checks](releases/v0.2.13.md#upgrade-checks) for their tested scope.
2. Clone the published source outside the project you want to maintain with
   `git clone --depth 1 --branch v0.2.13 https://github.com/jaredchu/context-docs.git`.
   Copy the complete `skills/context-docs` folder into the target project's
   `.agents/skills/` directory. Check that its `VERSION` reads `0.2.13`.
   If that folder already has the skill, reuse a matching copy and review
   [upgrade guidance](#upgrading) before replacing an older copy.
3. Run `freehand` from the project root and accept the folder-trust prompt if
   you trust the project. From that root, `freehand skills` should list
   `context-docs`. The listing confirms discovery.
4. In a fresh Freehand session in that project, ask it to read and apply the
   installed `.agents/skills/context-docs/SKILL.md` and adopt Context Docs.
   Ask it to reuse the existing documentation where it fits. Review the diff
   and check that the rule and entry point are in the project instructions
   Freehand loads. Then [save and resume](#use-it) using the project's Markdown.

If you are moving from another agent, keep the same checkout and context
entry point. A project-local `.agents/skills/context-docs` copy can be reused
in Freehand. In a trusted project, Freehand 0.1.5 uses the root `AGENTS.md`
when present and falls back to `CLAUDE.md` in its absence. If the maintenance
rule lives elsewhere, point the instructions Freehand loads to the existing
context. See [Freehand's instruction loading code](https://github.com/microsoft/FreeHand/blob/v0.1.5/src/freehand/session.py#L913-L924).

## Install in Codex

Ask the built-in installer:

```text
Use $skill-installer to install skills/context-docs from
jaredchu/context-docs at the published tag v0.2.12 into ~/.agents/skills/.
Check for existing context-docs or adopt-context-docs installations and
follow the upgrade guidance before replacing either. Preserve local
customizations and report the installed VERSION, which should be 0.2.12.
```

For a manual installation, clone the published source with
`git clone --branch v0.2.12 https://github.com/jaredchu/context-docs.git`.
Copy the complete `skills/context-docs` folder into `~/.agents/skills/`, or
into `.agents/skills/` at the project root for a project-only installation.
Check that the installed `VERSION` reads `0.2.12`. Use one scope to avoid
duplicate entries. For existing installations, see [Upgrading](#upgrading).
Restart Codex if the skill does not appear.
See the [official skill documentation](https://learn.chatgpt.com/docs/build-skills).

## Install in Claude Code

Copy the complete `context-docs` skill folder into `~/.claude/skills/` for
every project or `.claude/skills/` inside one project. Use one scope. If you
have either Context Docs skill installed, [review the upgrade guidance](#upgrading).
For a first installation:

```sh
(
  skills_dir="$HOME/.claude/skills"
  core="$skills_dir/context-docs"
  for target in "$core" "$skills_dir/adopt-context-docs"; do
    if [ -e "$target" ] || [ -L "$target" ]; then
      printf 'Skill already exists: %s\n' "$target" >&2
      exit 1
    fi
  done

  source_dir=$(mktemp -d "${TMPDIR:-/tmp}/context-docs.XXXXXX") || exit 1
  new_core=
  cleanup() {
    rm -rf -- "$source_dir"
    [ -z "$new_core" ] || rm -rf -- "$new_core"
  }
  trap cleanup EXIT
  trap 'exit 1' HUP INT TERM

  git clone --depth 1 --branch v0.2.12 https://github.com/jaredchu/context-docs.git "$source_dir" || exit 1
  mkdir -p "$skills_dir" || exit 1
  mkdir "$core" || exit 1
  new_core=$core

  cp -R "$source_dir/skills/context-docs/." "$core/" &&
  cat "$core/VERSION" || exit 1
  new_core=
)
```

The command checks both folder names to avoid mixing versions and removes
its temporary checkout. For a project-only installation, change the
`skills_dir` assignment to `skills_dir=.claude/skills` and run it from the
project root. Expect `0.2.12`. The packaged `agents/openai.yaml` is Codex
metadata. See [Use it](#use-it) for explicit adoption.

Direct `AGENTS.md` loading requires Claude Code v2.1.277 or later with its built-in
`agents-md` plugin enabled. By default, it loads `AGENTS.md` only when no
`CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists in the working directory
or its ancestors; user-level `~/.claude/CLAUDE.md` and managed instructions do not
disable that fallback. The Project instructions setting can instead load both
file types, only Claude files, or only managed instructions at launch. Older or
otherwise unsupported sessions can import `AGENTS.md` from `CLAUDE.md`.

Adoption targets the instructions actually loaded in the session. Confirm
the result: the rule should be in a loaded file, or included through that file's
supported import. Check `/context` and the Project instructions setting rather
than inferring loading solely from filenames. See the
[Claude Code skill](https://code.claude.com/docs/en/skills) and
[memory](https://code.claude.com/docs/en/memory) documentation.

Agents that understand `SKILL.md` folders can try the same instructions or
read the [standard](../skills/context-docs/references/standard.md) directly.
The [Grok Build guidance](#grok-build-experimental) and
[Antigravity guidance](#antigravity-experimental) describe earlier CLI
experiments and their limits.

### Development-source installs

For development work, deliberately select a reviewed source branch or commit.
Check `skills/context-docs/VERSION` and review changes since the published tag
before copying the complete package. Preserve local customizations and use one
installation scope.

## Grok Build (experimental)

Install and sign in to [Grok Build](https://x.ai/build), then open a terminal
at the root of the project you want to maintain. This experimental route
uses the v0.2.11 bundle with core 0.2.11 and adoption 0.1.18.

**Reuse an existing installation.** Run `grok inspect` from an already
trusted project. For a new folder you trust, `grok --trust inspect` saves
folder trust and lists what Grok discovers. Look for both
`context-docs` and `adopt-context-docs`. Before reusing them, check that the
`VERSION` files for the discovered pair read `0.2.11` and `0.1.18`.
Grok supports
[project and user skill directories](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md#skill-locations),
including `.grok/skills/`, `~/.grok/skills/`, and compatible shared locations.

**First project installation.** Run the command below from the target project root.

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

The command stops if either destination already exists, including symlinks.
If you need to replace existing copies, see [Upgrading](#upgrading). Expect
`0.2.11` followed by `0.1.18`.

**Adopt and check your setup.** Start `grok` in that project. Grok's
[folder trust](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/22-permissions-and-safety.md)
controls discovery of project skills and startup loading of `AGENTS.md`.
Run `/adopt-context-docs`, review the saved context and maintenance rule, and use
`/context-docs` or the prompts in [Use it](#use-it) for later work. If a skill
is missing or Grok uses a different copy, run `grok inspect` and check its
listed source and project instructions before changing your setup.

**What was checked.** One synthetic project passed explicit headless adoption
with a scoped edit permission and a fresh read-only resume. Interactive slash
expansion, automatic skill selection, ongoing maintenance after implementation,
and repeatability across CLI versions remain untested. See the
[Grok Build CLI check](../evals/grok-build/2026-12-01/README.md) for the setup and results.

<a id="antigravity-provisional"></a>
## Antigravity (experimental)

**Earlier Antigravity experiment.** The checks used the CLI. App and IDE were
untested.
Bounded CLI results remain mixed. The [original `agy 1.5.7` trial](../evals/antigravity/2026-11-17/README.md)
did not complete adoption, refresh or audit. The [scoped follow-up on `agy 1.5.9`](../evals/antigravity/2026-11-17-scoped-rerun/README.md)
retains those failures and the new outcomes: a denied-shell adoption control
completed, while scoped adoption reached its 240-second limit without edits.
Read-only audit passed; refresh ended blank after an ungranted search, and a
separately frozen search-capability attempt timed out after searches succeeded.
A later [600-second follow-up](../evals/antigravity/2026-11-17-long-timeout/README.md)
completed both fresh behavioral cases: adoption in 160.531 seconds and refresh in
306.391 seconds. Adoption still lacks a direct adoption-skill file read; automatic
instruction loading remains unverified. The report retains the refresh final
answer's unsupported link-verification claim and the limits of timeout comparisons.
The parent model remained `gemini-3.8-flash-medium`; the account tier was unknown.
That follow-up kept core **0.2.7** and adoption **0.1.16**. It used a
task-specific read-only command helper and permission note, not a skill-package
adapter or an installation requirement. These independent cases do not establish
a repeatable end-to-end workflow or automatic instruction loading.

**Project installation (tested placement).** Keep both complete skill folders
side by side in `.agents/skills/` at the root of your project. Reuse existing
copies instead of creating duplicates. For a first installation, run from that
project root:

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
follow the [upgrade steps](#upgrading).
The earlier CLI trial used v0.2.7. Tests for the v0.2.11 commands use a simulated clone.

**Other locations (documented, untested).** Google's [skills reference](https://antigravity.google/docs/skills)
lists `~/.gemini/config/skills/` as the shared global location. It also lists
legacy CLI locations `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`,
which the App does not read. Use one scope. Global placement, duplicate precedence,
interactive sessions, App and IDE behavior were not tested here.

**Instructions and use.** Keep the maintenance rule in the project's `AGENTS.md`
or `GEMINI.md`; preserve equivalent existing rules. Google's [rules reference](https://antigravity.google/docs/rules)
describes loading from the working directory and parents up to the repository
root, with global-file differences between surfaces. Start `agy` in the project
and invoke `/adopt-context-docs`; later use `/context-docs` or the ordinary prompts
below. The scoped follow-up used this print-mode form, with additional scoped permissions:

```sh
agy --settings '{"useG1Credits":false,"modelProvider":"","agentMode":""}' \
  --model gemini-3.8-flash-medium \
  -p "/adopt-context-docs Adopt Context Docs in this project."
```

Choose a model included in your own plan. Listed models do not establish
entitlement. The session-only settings above disable credit fallback and keep
the account backend; see Google's [settings](https://antigravity.google/docs/settings?tab=cli)
and [credits reference](https://antigravity.google/docs/cli/credits/).

**Limits and troubleshooting.** Print mode can edit files, subject to permissions;
it is not a read-only mode. State audit-only intent and review the diff. Do not
bypass permissions to reproduce these checks. The original trial denied all shell
commands; the follow-up allowed only a guarded helper for fixture enumeration,
Git status and bounded literal text search. Unknown commands stayed subject to review, web/MCP were denied,
and audit writes were explicitly denied. In headless mode, a denied tool can still
lead to exit zero: check the actual result and preserved files. A `command(*)`
deny or ask rule shadows specific allows. Ordinary command-prefix grants can
accept additional arguments; file permissions do not sandbox shell commands.
Use appropriately scoped access for your project, not a blanket bypass. See the
[follow-up protocol and enforcement limits](../evals/antigravity/2026-11-17-scoped-rerun/README.md#permissions-and-controls).
Native slash expansion is reported separately from a direct `SKILL.md` read,
and a successful task does not prove automatic instruction loading. If skills
are missing, check the project path and start a new conversation; the CLI also
documents `/skills reload`. The initial attempt to set `agentMode: "default"`
was rejected before inference in the original trial, whose amended protocol
omitted the key. Scoped follow-up sessions explicitly set `agentMode: ""`
(the documented Default mode). Startup events confirm `request-review` but do
not separately expose the execution mode; the ungranted search in the refresh
case was observed to require review and was soft-denied.

## Use it

### Adopt with core 0.2.12

Core 0.2.12 makes adoption an explicit operation of
`context-docs`. Use the [Freehand adoption request](#install-in-freehand).
For the earlier Codex route, ask `Adopt $context-docs`. In Claude Code, ask it
to read the installed `context-docs/SKILL.md` and adopt Context Docs in this
project. Adoption merges one maintenance rule and one context entry-point line
into the instructions the client uses, for example:

```text
Use the context-docs skill for documentation audits and after meaningful
changes to project facts, decisions, procedures, blockers or next actions.
Context entry point: docs/project-context.md
```

It reuses equivalent existing guidance and adds no dated marker. Existing
`Method:`, `Adopted:`, `Entry point:` and `Context storage:` lines, their
dates and context paths stay as they are. Audits and ordinary initialization
or maintenance do not add maintenance rules. The report separates the
documented loading route from evidence that this session loaded the file.
For the experimental v0.2.11 setup, use `/adopt-context-docs` in
[Grok Build](#grok-build-experimental) or [Antigravity](#antigravity-experimental).
The earlier setup recorded a dated adoption marker. Its
[version-specific guide](https://github.com/jaredchu/context-docs/blob/v0.2.11/docs/getting-started.md#use-it)
describes the marker.

After adoption, a loaded project maintenance rule tells the agent to maintain
context after meaningful changes during normal work. You do not need to mention
Context Docs in every prompt. Check that the agent loads the rule and review its
edits; skill installation alone does not establish ongoing project maintenance.

You can also ask directly, for example if an update was missed:

```text
Update this project's context from the work we just completed.
Preserve the existing layout, approved decisions, and unresolved blockers.
```

Explicit skill prompts are optional ways to request a focused audit, update or
initialization. The following examples use Codex syntax; replace `$context-docs`
with `/context-docs` for Claude Code, Grok Build or Antigravity:

```text
Use $context-docs to audit this project's context documents. Report the gaps
without editing files.
```

```text
Use $context-docs to update project context from the work we just completed.
Preserve the existing layout, approved decisions, and unresolved blockers.
```

```text
Use $context-docs to establish a minimal context entry point for this project.
Use existing docs and code as evidence; mark anything you cannot verify.
```

Select information by audience and destination, using the public, private-team
and personal-project examples in the
[standard](../skills/context-docs/references/standard.md#audience-and-destination).

The workflow reads existing context, checks relevant evidence, updates canonical
sections, consolidates duplication, and reviews the resulting diff and links.
An audit stays read-only. Maintenance produces ordinary, reviewable file edits.

<a id="first-handoff-check"></a>

### Verify a resumed session

Optional. Before continuing work in a
[resumed session](../README.md#3-resume-with-the-saved-context), you can check
what it takes from your saved context. In a new session in the same project, send:

```text
Read this project's context entry point and its relevant linked documents.
Using only those saved files, report the recorded decision most relevant to the
next task and its reason, any blockers, and the next action. Cite the file and
section for each answer. Say what is missing rather than guessing from code or
memory. This is read-only: do not change files or continue implementation.
```

If the session cannot find the entry point, replace "this project's context entry
point" with its path from your README, documentation index, or the entry-point
line in your project instructions (an older adoption marker's `Entry point:`
field). Compare the answer with the saved note yourself.
If an answer is missing, wrong or uncited, inspect the note and use the
troubleshooting prompt below. This checks explicitly directed reading, not
automatic loading of instructions, skills or context. For another checkout,
follow the [transfer guidance](#moving-shared-context-to-another-checkout) first.
For practice, follow the [Reading Queue walkthrough](https://context-docs.com/examples/reading-queue/).

### Troubleshoot setup and saved context

When a skill is available, start with the ordinary read-only audit in
[Use it](#use-it). If the skill is unavailable or the audit does not explain the
problem, paste this ordinary-language prompt without invoking a skill; it can
report missing skill availability. Name your context entry point if you know it.

```text
Troubleshoot Context Docs setup and saved context for this open project.
This is read-only. Report in chat; do not create or edit files, settings or logs,
install or upgrade skills, commit, push or publish. Do not
enumerate, search or read transcripts, native memory or historical records.

1. Read the project's instructions and README or documentation index. Locate
   the maintenance rule and declared context entry point. Follow the relevant
   instruction-file references; distinguish a configured route from evidence
   that the current client loaded it.
2. Read the named entry point directly, even if ignored files are absent from
   search. Check relevant links and claims against the project evidence needed
   for the reported problem. Check that the saved context exists in this
   checkout; where Git is available, report tracked, untracked or ignored status
   using path-scoped queries for the named context files, without changing it.
   Use known paths rather than broad searches that could enumerate unrelated files.
   Respect intentional local-only storage. Identify specific contradictions or
   stale claims; do not infer staleness from age alone.
3. Distinguish skills advertised by this client from installed files you can
   inspect. Read only SKILL.md and VERSION for context-docs and adopt-context-docs
   in the current client's installation locations: .agents/skills or
   ~/.agents/skills for Codex; .claude/skills or ~/.claude/skills for Claude Code;
   .grok/skills or ~/.grok/skills for Grok Build, or the source reported for
   those two skills by grok inspect; .agents/skills for Antigravity; or an
   installation path I explicitly supply. Open those named package files
   directly; do not enumerate unrelated skills or other user directories. If a
   package or path is unavailable, report that limit and continue the project
   checks without requiring a skill invocation. Read installed versions from
   installed VERSION files, not this project's source or README.
   Keep personal installation locations and versions in this chat report only.
4. Report loading as "not verified by this check". List evidence I supply or
   that is directly visible in this session separately with its scope; do not
   infer automatic loading from a filename, a marker, an advertised skill or a
   successful file read. Do not start another session or run a behavioral test.

List the files examined, then report each discrepancy or unknown with its
evidence and a suggested repair. Suggest repairs without executing them.
If none are found, say "No discrepancies found in the files examined" and list
remaining unknowns. Do not certify accuracy, freshness or successful loading.
```

This prompt produces a scoped troubleshooting report, not a health score.
For installation locations, see
[Codex installation](#install-in-codex),
[Claude Code installation](#install-in-claude-code) and the
[experimental Grok Build setup](#grok-build-experimental). The Claude Code section also
describes `/context` and the Project instructions setting; this guide documents
no equivalent Codex instruction-loading check. Missing evidence stays unknown.
Behavior in a newly opened client and newcomer usability remain untested.

### Switch between Codex and Claude Code

Use the same saved project Markdown in either client. Before switching, update
context from completed work and review the code and document diff. Stop the
outgoing writer, then open the same checkout in the other client and explicitly
ask it to read the entry point, check current evidence and continue the next
authorized task. Saved uncommitted files are visible in that checkout; unsaved
editor buffers are not. If you use another checkout, follow the transfer guidance
below. Native memory, conversation and runtime state are not synchronized.

Install the skills separately for each client when you want ongoing Context Docs
maintenance, and confirm that the maintenance rule is in instructions it loads.
The [Claude setup](#install-in-claude-code) explains supported instruction routing.
Do not create competing copies of the project context or run both writers at once.
Try [Codex → Claude Code](https://context-docs.com/examples/switching-codex-claude/)
or [Claude Code → Codex](https://context-docs.com/examples/switching-claude-codex/).
The [example record](switching-agents-examples.md) separates authored guidance
from the bounded native checks.

### Moving shared context to another checkout

Within your already-authorized Git workflow, include relevant shared-context
changes alongside the code and confirm the destination checkout has them before
starting a new session. Context Docs does not synchronize files or model memory.
For ignored [local-only context](#local-only-context-excluded-from-git), use your
existing private transfer/backup procedure; cloning the repository omits it.

### Refresh after outside work

When context has drifted after work in another session or tool, ask the existing
skill to reconcile it with current project evidence:

```text
Use $context-docs to refresh this project's context against current project evidence.
```

Name relevant changed files, reports or a known revision range when useful. The
existing maintenance guidance covers supported updates, safe consolidation,
preserving decisions and unresolved work, and leaving files unchanged when no
durable update is needed. Review the resulting diff and verification limits.
Refresh here means maintaining the project's documents during the active session.

If no durable update is needed, report what was checked and its material limits,
then stop. A routine no-change refresh needs no report file,
commit or website publication. Separate explicit recording or publication
requests retain their own scope; they do not make unchanged state new evidence.

The [focused v0.2.6 baseline](../evals/refresh/baseline-0.2.6-2026-10-26/README.md)
repaired synthetic accumulated drift and made no changes on a second fresh run.
That case supported documenting the invocation without changing the skill or its
version. It used an explicit skill path on one client; it does not establish
automatic selection or general reliability. Existing adoption rules and storage
choices still apply; no skill upgrade or re-adoption is needed for this prompt.

### Sharing and portable references

Before saving context, the agent reviews its additions
for the intended readers. Shared project context should omit incidental usernames,
private evidence locations, account identifiers and personal installation state.
Summarize the relevant tool finding instead of copying raw output. Keep secrets
out of both shared and local context. Git tracking and sharing determine who can access saved files.

Use repository-relative links to project files. For privately retained evidence,
cite a suitable public summary, stable evidence ID or hash and state access limits;
a hash alone does not let another reader inspect the evidence. Useful machine
paths can remain in appropriate local notes. If paths or environment versions
explain a failure, retain the necessary conditions and relationships in an
authorized public derivative, with provenance and limits. Preserve originals.

Record meaningful outcomes once and link to their canonical detail. Avoid repeated
installation/preservation assurances unless they establish a relevant condition
or requested check. Keep decisions, rationale, uncertainty, blockers and the next
action clear. This is guidance for selecting new content, not automatic redaction,
a guarantee against disclosure, or permission to rewrite history or move records.
Existing layouts and storage choices remain in effect.

In the [v0.2.6 candidate smoke](../evals/content-filtering/smoke-0.2.6-2026-10-19/README.md),
both clients pass visible saved-Markdown checks. Claude could not locate an
unlinked private operator note with its restricted tools; filtering incoming
content from that note remains untested. These guided checks establish no general
privacy guarantee or automatic everyday application.

Make shared context discoverable: link it from the project README or
documentation index. For a fresh session, ask the agent to start there and read
the linked context before working. A context file's presence alone does not ensure
that an agent will read it. This routing is already part of the skill's
initialization workflow.

### Clarity during context updates

Prefer clear, direct sentences and consistent project terms within authorized edits. Preserve
conditions, uncertainty, rationale and evidence; keep existing layouts and unrelated
owner text. No ASD-STE100 compliance or special invocation is required.

The [qualified clarity checks](../evals/clarity/smoke-0.2.4-2026-10-17/README.md)
retain Claude's unsupported pronoun in its chat report, with saved Markdown
unaffected. They do not establish comprehension gains or automatic everyday application.

### When sessions share a context file

When multiple agents or sessions work on the same context file concurrently,
coordinate one writer at a time for that file. Other participants pass their
findings to the writer. Prefer narrow edits. If an edit conflicts or reports stale text,
reread the current file and reconcile everyone's changes before retrying;
do not replace newer contributions with an old snapshot.

Installing the skill in both Codex and Claude Code does not coordinate sessions.
Concurrent sessions in a shared checkout can still target the same context file.
When splitting work across models, assign context maintenance to one participant
before parallel work begins; others return context findings instead of editing
that file independently. Change writers through an explicit handoff.

This rule guides coordination and provides no file locking or automatic merge
guarantee. Existing project setups stay unchanged unless separately updated.
See the [core rule](../skills/context-docs/SKILL.md#make-the-smallest-useful-update).

The [qualified candidate smoke](../evals/concurrency/smoke-0.2.5-2026-10-17/README.md)
retains Claude's second mismatch without a reread and Codex's corrected checking error.
These guided cases do not test simultaneous writers or establish general
conflict prevention. Publication alone does not upgrade installed skills.

### Progress in Markdown

Ordinary maintenance keeps the documented goal, relevant outcomes, blockers and
next action findable in your existing context. If the project already has an
inline or linked overview, such as a status list, table, path or progress file,
the agent updates it from evidence in its current format, location and links.
The core skill does not create a separate progress view or
impose a display format, including during adoption and initialization.

You can still ask for a summary, or for a comparison with past attempts, in
ordinary language. The agent answers from the context and its evidence. Without
relevant dated records or Git history, repetition stays unknown.

Earlier releases offered a named visualization workflow and created a small
inline view by default during adoption. That behavior remains in installed
packages through v0.2.11 until you upgrade. See the
[v0.2.11 progress guidance](https://github.com/jaredchu/context-docs/blob/v0.2.11/skills/context-docs/references/progress.md),
the [historical example format](../examples/progress.md), the
[validation boundary](../evals/progress/README.md#validation-boundary) and the
[feature boundaries](releases/README.md#feature-boundaries-for-older-installations).

For a work item that needs its own handoff, see the
[opt-in Markdown ticket variation](../examples/progress.md#opt-in-markdown-ticket).
Core 0.2.10 introduced a [shared ticket lifecycle](../skills/context-docs/references/tickets.md)
for existing ticket projects and explicit ticket requests, including filing
completed tickets and reopening them. See the [v0.2.10 release notes](releases/v0.2.10.md).

### Starting from earlier notes

During initialization, the agent should check current implementation or configuration claims against
relevant project sources before carrying them into the new context. It should preserve approved
decisions, their rationale and unfinished work. For example, old notes may report
a 10-second timeout while configuration sets 20; record the configured value and
distinguish the older claim. Configuration alone does not verify runtime behavior.
This is part of the skill's setup guidance and needs no additional invocation.

## Local-only context (excluded from Git)

This section is for projects that already keep context in Git-ignored files.
Installing, upgrading or adopting the skill keeps your storage, paths and
instruction lines as they are.

Ignored files may be missing from searches, so a new session should read the
named entry point directly, for example:

```text
Read .context/local/project-context.md and its relevant linked documents directly.
Keep this context local-only and use it to continue the next task.
```

Use your own path. Before editing, the agent checks that every target is
untracked and that an ignore rule covers it, including files in subdirectories
and rules that start with `!`. If a file is tracked or not ignored, the agent
reports which file and why, and leaves it alone until you decide. It does not
move or untrack context on its own, and it keeps local content out of shared
docs, tracked instructions and exports. An ignore rule does not erase old commits.
The [packaged local-only guide](../skills/context-docs/references/local-only.md)
has the full checks.

Git exclusion is not encryption or a promise that an agent cannot read the files.
Local files do not travel with clones, other worktrees or other machines; arrange
your own backup or transfer if needed. A missing local entry point requires
restoration or fresh initialization, not invented history. Audits stay read-only.

To keep new notes out of a repository, you can use a separate wrapper project
with its own context. Its notes link to the other project by an explicit path,
such as `../app/docs/project-context.md`. Open the agent in the wrapper and give
the session read access to the other project; if the client cannot reach it, the
agent should report that instead of guessing. The other project stays unchanged
unless you ask for edits there.

The published v0.2.11 bundle can still set up new local-only context; see
[its guide](https://github.com/jaredchu/context-docs/blob/v0.2.11/docs/getting-started.md#local-only-context-excluded-from-git).

## What is standardized?

| Concern | Convention |
| --- | --- |
| Structure | Shared document roles, mapped to existing files |
| Truth | Distinguish observations, approved decisions, proposals and unknowns |
| Maintenance | Refresh current state after meaningful work; preserve evidence |
| Growth | Consolidate repetition, link to details, retain useful history |
| Portability | Keep canonical content in readable Markdown with source links |

A project with `context.md` and one with `docs/project-context.md` can follow the
same method. No forced directory migration or universal document-size limit.

## Upgrading

For Freehand, check the active copy before following the
[project-local setup](#install-in-freehand). If another client needs a
previous version in the same `.agents/skills/` directory, leave that copy
intact and use a separate checkout. For an authorized upgrade of an older
pair, [back up both folders together](#retiring-the-separate-adoption-skill)
and restore both if you roll back.

For a copied v0.2.12 folder,
review local customizations and move the whole old folder outside all skill
discovery paths. Keep it until the new copy is verified. Copy the complete
v0.2.13 folder into the same location, check `VERSION` and run `freehand skills`
from the trusted project. If the copy is incomplete or not discovered, move it
aside and restore the original. Review any Git changes separately. Keep the
existing context and instructions. Do not replace installer-managed symlinks
by hand. The steps below cover earlier clients and package layouts.

For Codex and Claude Code, upgrade to the single v0.2.12 skill in the scope
your client already uses. The experimental Grok Build and Antigravity
routes follow the [v0.2.11 upgrade steps](https://github.com/jaredchu/context-docs/blob/v0.2.11/docs/getting-started.md#upgrading).
Existing project instructions and context stay in place.

1. **Find the active skills directory.** Use the path your client loads for
   this installation. Keep the same directory when replacing the packages.

   | Client | Project directory | User directory |
   | --- | --- | --- |
   | Codex | `.agents/skills/` | `~/.agents/skills/` |
   | Claude Code | `.claude/skills/` | `~/.claude/skills/` |

   These steps apply to copied package folders. If an installer manages your
   folders or symlinks, use that installer's replacement procedure for the same
   scope, version and selected packages. Check where any shared link points
   before changing its source, since it may serve other clients.

   If an experimental client discovers the same v0.2.11 pair and you still
   use that route, keep the pair in its existing location. Use v0.2.12 in
   a separate project or installation location only after confirming each
   client discovers its intended version. If both routes need the same
   location, keep the shared install on v0.2.11.

2. **Prepare the pinned replacement.** From a directory outside the target
   project and all active skill directories, clone the release into a new folder.

   ```sh
   git clone --depth 1 --branch v0.2.12 https://github.com/jaredchu/context-docs.git context-docs-v0.2.12
   ```

   Continue only after the clone succeeds. In that checkout, verify
   `skills/context-docs/VERSION` is `0.2.12`. Review your local customizations
   and carry forward only the changes you still need.

3. **Back up and replace.** Move the old `context-docs` folder and any
   `adopt-context-docs` folder to a backup outside the directories your client
   scans. Copy the complete `context-docs-v0.2.12/skills/context-docs` folder
   into the original core path. If the copy fails, move any partial replacement
   aside and restore the backups to their original paths.

4. **Verify the active copy.** Check its `VERSION` and confirm the client uses
   the intended installation. Start a fresh session to check discovery if needed.

### Retiring the separate adoption skill

Core 0.2.12 folds adoption into
`context-docs` and ships no `adopt-context-docs` package. When an authorized
upgrade installs a core that includes explicit adoption, move the old
`adopt-context-docs` folder to the same backup location as the old core instead
of keeping it beside the new one; the old wrapper expects its matching core.
Replace `$adopt-context-docs` with `Adopt $context-docs` in Codex. In Claude
Code, ask it to read the installed `context-docs/SKILL.md` and adopt Context
Docs instead of running `/adopt-context-docs`. Existing project maintenance
rules, adoption markers, dates and context paths keep working and need no edit.
The predecessor remains available at its published tag:
[adopt-context-docs 0.1.18 in v0.2.11](https://github.com/jaredchu/context-docs/tree/v0.2.11/skills/adopt-context-docs).

The [v0.2.12 upgrade check](releases/v0.2.12.md#candidate-and-upgrade-checks)
exercised clean replacement, rollback, repeat adoption and read-only
resumption in disposable Codex CLI and Claude Code projects.

The [v0.2.9 upgrade check](releases/v0.2.9.md#candidate-checks) verified clean
replacement in disposable Codex and Claude Code project directories. In-place
overwrite was outside that check. See the [release history](releases/README.md)
for version-specific changes.

<a id="optional-logging"></a>
<a id="auto-logging"></a>
<a id="auto-logging-for-local-only-context"></a>

### Older JSONL journal setups

The v0.2.9 bundle (core 0.2.9 and adoption 0.1.17) retires optional JSONL
capture and the auto preference. The published v0.2.8 bundle retains its
[historical journal guide](https://github.com/jaredchu/context-docs/blob/v0.2.8/skills/context-docs/references/event-journal.md).

When adopting the newer source in a project that used this feature, keep the
existing Markdown entry point, maintenance rule and JSONL files. The old
`Event journal:`, `Event journal directory:` and Context Docs auto preference
lines can be removed from the instructions you control. This includes settings
whose value is `off`. If your installation method copies over the old package,
review customizations and use a clean replacement so the retired guide and two
helper scripts leave the installed core folder. Keep existing JSONL files and
their directories. Use snapshots or backups for full document recovery.

## Previous Cursor support

### Cursor (experimental)

Grok Build replaces Cursor in the current installation guide.

<a id="cursor-cli-limits-and-troubleshooting"></a>
<a id="limits-and-troubleshooting"></a>
#### Cursor CLI (experimental)

See the [original Cursor installation guide](https://github.com/jaredchu/context-docs/blob/b60b9a4f0c2a072a6d97fb2353f0b29e34ed617b/docs/getting-started.md#cursor-experimental)
and the [November 17 Cursor CLI trial](../evals/cursor/2026-11-17-free/README.md)
for the historical setup, outcomes and limits.
