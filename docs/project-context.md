# Project context

Context Docs helps people preserve decisions, current work and next steps across
AI sessions using their project's Markdown. The
[v0.2.11 GitHub prerelease](https://github.com/jaredchu/context-docs/releases/tag/v0.2.11)
bundles core **0.2.11** and experimental adoption **0.1.18**. The
[installation guide](getting-started.md) selects this bundle. See the
[bundle notes and verification results](releases/v0.2.11.md). The earlier
[v0.2.9 release](releases/v0.2.9.md) retired optional JSONL capture and
preserved historical records.

The [scoped technical beta](technical-beta.md) covers project-scoped core
installation, shared Markdown maintenance, and read-only same-client handoff on
the tested macOS arm64 configurations. The maintainer accepted programmatic
checks as the gate. The verified routes use `$context-docs` in Codex CLI and
an explicit read of the project skill file in Claude Code.

## Purpose and scope

The core skill audits, initializes and maintains context. The adoption skill sets
up or reuses a project maintenance rule. Both use existing layouts, including
Markdown progress views and opt-in local-only storage. Ordinary maintenance
runs during active sessions and needs no runtime or cloud service.

This public repository serves skill users and contributors. Keep maintainer
workflows in their private destination and use suitable public summaries or
evidence IDs when needed. See the [public context decision](project-decisions.md#public-project-context-boundary).

## Current focus

- **Goal:** Preserve accurate project context with little manual organization.
  - **Available:** Use the [standalone workflow](getting-started.md#use-it) and
    the [Reading Queue walkthrough and cross-client handoffs](switching-agents-examples.md).
  - **Optional workflow:** The [Markdown ticket example](../examples/progress.md#opt-in-markdown-ticket)
    shows work-item handoffs. Core 0.2.10 adds a shared
    [ticket lifecycle](../skills/context-docs/references/tickets.md) for filing
    completed tickets and reopening them in projects that opt in.

## Decisions

- Keep Markdown/Git authoritative and cloud integrations optional. Preserve
  observations, approvals, proposals and unknowns with their sources, and choose
  detail by audience and lasting usefulness. See the [standard](../skills/context-docs/references/standard.md).
- Judge effectiveness by accuracy, useful handoff and the effort of setting up,
  prompting, organizing and correcting context. File size and model cost are
  diagnostics. See the [learner validation decision](project-decisions.md#review-follow-up-and-learner-validation).
- The [journal removal decision](project-decisions.md#retire-optional-jsonl-event-capture)
  keeps current maintenance in Markdown and preserves historical records.
- Preserve existing layouts, approved decisions and frozen evidence. Follow the
  [no-change stop rule](project-decisions.md#refresh-recording-and-publication-boundary)
  and the [deployment checklist](../site/README.md#deployment-checklist). Publication,
  release and installed upgrades each use their own authorization.

## Current state

- **Client support:** Codex and Claude Code have standalone instructions.
  [Grok Build](getting-started.md#grok-build-experimental) and
  [Antigravity](getting-started.md#antigravity-experimental) have experimental
  CLI support. Antigravity App and IDE were not separately tested.
- **Installation:** The [Claude Code](getting-started.md#install-in-claude-code)
  and [Antigravity](getting-started.md#antigravity-experimental) first-install
  commands use temporary checkouts and guard existing skills. The [upgrade
  steps](getting-started.md#upgrading) preserve the active scope and package
  selection. [Shell regression tests](../site/test_build.py) use simulated clones.
- **Website:** The [installer deployment](../site/README.md#installer-safeguards-and-upgrade-guidance)
  verified the guarded installer commands on the live homepage and setup guide.
  The [homepage comic and onboarding update](../site/README.md#homepage-comic-and-onboarding)
  puts the project explanation and setup near the top of the README and
  shows the comic in the homepage hero. The live desktop and phone layouts
  passed browser checks. Relevant pushes to
  `main` deploy through Workers Static Assets. The
  [Reading Queue app record](reading-queue-example.md) covers its separate deployment
  and walkthrough checks. [Search indexing and AI citations](../site/README.md#search-discovery)
  remain unestablished.
  - **Website audit fixes published on 2026-12-06.** The Reading Queue audit
    links to `tutorial-start`. Its comparison keeps `tutorial-complete` and
    links to later clarifications on `main`. The homepage points to the
    Guide for all four install commands and the tested project-scoped beta
    scope. The homepage keeps a short CSV handoff, Examples holds the full
    fictional walkthrough and maintenance case, the Guide holds the
    progress prompt, and Experiments links earlier release checks to their
    evidence. The site passed build and live Chrome checks.
    [Deployment receipt](../site/README.md#website-audit-fixes)
- **Discovery:** [GitHub metadata](github-discovery.md) and the
  [skills.sh refresh workflow](skills-sh-refresh.md) have their own procedures.
  The [v0.2.10 discovery check](releases/v0.2.10.md#discovery-verification)
  verified both packages in an isolated install and records the listing checks.
- **Project setup:** [AGENTS.md](../AGENTS.md), imported by [CLAUDE.md](../CLAUDE.md),
  records the maintenance rule. For existing JSONL records, see the
  [upgrade note](getting-started.md#older-jsonl-journal-setups).

## Evidence and limits

- [Evaluation results](evaluation-results.md) retain native trials, comparative
  studies, failures and grading limits. A skill-specific accuracy advantage,
  lower effort for intended users, reliable automatic instruction loading and
  general reliability remain unestablished. Separate mechanical checks from model
  behavior. [Refresh observations](refresh-observations-2026-10-26.md) keep the
  real-repository checks distinct from synthetic trials.
- [User feedback and owner confirmation](../evals/user-feedback/README.md#anonymous-early-feedback)
  describe useful continuity, cross-machine use and concrete friction. They do
  not establish measured effort savings or use of the frozen r1 trial materials.
- The [Grok Build check](../evals/grok-build/2026-12-01/README.md) covers the
  published bundle in one synthetic project. The historical
  [Cursor trial](../evals/cursor/2026-11-17-free/README.md) and
  [Antigravity follow-up](../evals/antigravity/2026-11-17-long-timeout/README.md)
  retain loading and repeatability gaps. The
  [resume and troubleshooting guide](getting-started.md#verify-a-resumed-session)
  provides authored prompts whose human usefulness is unmeasured.
- The [CLI handoff field note](evaluation-2026-11-30-cli-handoff.md) records a
  completed Antigravity → Cursor handoff and an incomplete Cursor → Antigravity
  handoff after a headless permission denial on one synthetic project. A local
  follow-up used a project-local agent configuration for the Antigravity reader.
  Repeatability under default headless settings remains open.

### Instruction consolidation

The v0.2.11 bundle uses core **0.2.11** and adoption **0.1.18**. Core owns the
preservation, storage and coordination rules. The packaged standard holds the
[shared-file handoff](../skills/context-docs/references/standard.md#shared-file-handoff)
procedure, and adoption distinguishes a documented loading route from evidence
of automatic loading in a session.

On 2026-12-05, static package, link and version checks, 104 targeted offline
tests and 52 site tests passed on the initial candidate. Four fresh Codex CLI
0.173.0-alpha.4.1 sessions requested
gpt-6.2-astra at medium effort and explicitly read project copies of the candidate
skills in synthetic Git projects. The refresh prompt limited edits to the ignored
context file.

| Check | Observed result |
| --- | --- |
| Standalone local-only maintenance | Updated only the ignored context file. Preserved the approved-versus-configured retry budget, rationale, bounded evidence, restore blocker and uncommitted recovery YAML. |
| Repeat maintenance and audit | Each left project files and Git metadata byte-identical. The audit identified the stale timeout and retry claims and cited their sources. |
| Repeat local-only adoption | Explicitly read both candidate skill files and the workspace instruction file. Left project files and Git metadata byte-identical, including the existing marker, settings and saved JSONL. Reported automatic workspace-client instruction loading as unconfirmed. |

These fixture results cover explicit reading and observed file changes. Automatic
activation, live concurrent writers, cross-client transfers and general
repeatability remain open for this candidate.

The review revision passed the same four cases and three additional cases in
fresh Codex CLI sessions with the same requested controls. Adoption reported the
missing sibling and the older core 0.2.10 and left those fixtures byte-identical.
In the legacy upgrade, only `AGENTS.md` changed. The maintenance rule dropped
the active journal instruction and retained the adoption marker, local-only entry
point and old setting. The saved JSONL stayed byte-identical. Static checks,
104 targeted offline tests and 52 site tests passed again.

### Packaged v0.2.11 verification

On 2026-12-06, project-local installations in Codex CLI and Claude Code
matched all 14 packaged files for core 0.2.11 and adoption 0.1.18. Each
client used three fresh sessions on an equivalent synthetic project.
Adoption changed only the client instruction file after reading the
sibling core and its version. Maintenance changed only shared Markdown,
preserving the approved retry ceiling, rollout blocker and source links.
Read-only resumption recovered the decision, current receipt, blocker and
next action without changing project files, HEAD or the index.

The observed routes used explicit requests in Codex CLI 0.173.0-alpha.4.1
and direct project-file reads in Claude Code 2.1.337. This covers
project-scoped core maintenance and same-client resumption. Adoption
remains experimental.

The [website release check](https://context-docs.com/experiments/#v0211-packaged-checks)
summarizes the packaged workflow alongside the earlier release checks.

### v0.2.11 publication

The GitHub prerelease and live site shipped from `f48529d` on 2026-12-06.
The downloadable bundle and GitHub source archives contained the 14 tested
package files. The live Guide served the updated install commands.
[GitHub prerelease](https://github.com/jaredchu/context-docs/releases/tag/v0.2.11) ·
[Deployment workflow](https://github.com/jaredchu/context-docs/actions/runs/47612565979)

## Next actions

- Maintain the standalone workflow in ordinary use and address concrete issues
  with focused checks. The [unfamiliar-user trial materials](../evals/user-feedback/README.md#prepared-material-set-r1)
  are available for separately scoped follow-up. The
  [comparison protocol](../evals/discrimination-protocol.md) remains a separate proposal.
- [v1.0.0 validation](v1.0.0-readiness.md) and
  [Codex plugin runtime work](project-decisions.md#codex-plugin-runtime-deferral)
  remain deferred. The [older plugin candidate](plugin-candidate.md) retains its
  bounded Claude result and unresolved eligibility, activation and upgrade questions.
  Broader native-client testing, a web viewer and ChatGPT integration remain
  deferred.

## Canonical references

- [Decision history](project-decisions.md) · [Contributor rules](../CONTRIBUTING.md)
- [Overview](../README.md) · [Usage guide](getting-started.md) · [Standard](../skills/context-docs/references/standard.md)
- [Release history](releases/README.md) · [Changelog](../CHANGELOG.md) · [Deployment history](../site/README.md#latest-deployment)
- [Evaluation scenarios](../evals/README.md) · [Outside-contributor packet](../evals/external-validation/README.md)
