# Project context

Context Docs helps people preserve decisions, current work and next steps across
AI sessions using their project's Markdown. The
[v0.2.13 scoped technical beta](https://github.com/jaredchu/context-docs/releases/tag/v0.2.13)
contains core **0.2.13**. Its
[single-skill package](releases/v0.2.13.md) is used in the
[Freehand setup guide](getting-started.md#install-in-freehand). The
[v0.2.11 bundle](releases/v0.2.11.md) paired core **0.2.11** with adoption
**0.1.18** for the Grok Build and Antigravity experiments.
The earlier
[v0.2.9 release](releases/v0.2.9.md) retired optional JSONL capture and
preserved historical records.

The original v0.2.12 [scoped technical beta checks](technical-beta.md#v0212-scope) cover
project-scoped core installation, explicit adoption, shared Markdown maintenance
and read-only same-client resumption on the tested macOS arm64 configurations.
The verified routes use `$context-docs` in Codex CLI and an explicit read of
the project skill file in Claude Code.

## Purpose and scope

The core skill audits, initializes and maintains context. In v0.2.11, a
separate adoption skill sets up or reuses a project maintenance rule; in the
v0.2.12 prerelease, explicit adoption is a core operation. Both keep existing
layouts, overviews and storage choices, including existing Git-ignored context.
Ordinary maintenance runs during active sessions and needs no runtime or cloud service.

Freehand is the primary client for development, documentation and verification.
Other agents may work on a best-effort basis. See the
[support decision](project-decisions.md#freehand-first-support).

This public repository serves skill users and contributors. Keep maintainer
workflows in their private destination and use suitable public summaries or
evidence IDs when needed. See the [public context decision](project-decisions.md#public-project-context-boundary).

## Current focus

- **Released v0.2.13, 2026-12-25:** shorter maintenance guidance with separate
  [adoption](../skills/context-docs/references/adoption.md) and
  [upgrade](../skills/context-docs/references/upgrades.md) references.
  See the [paired CLI checks](#maintenance-and-resumption-comparison).
  The [upgrade checks](releases/v0.2.13.md#upgrade-checks) cover copied
  project-local skills in Freehand CLI 0.1.6.

- **Goal:** Preserve accurate project context with little manual organization.
  - **Available:** Use the [standalone workflow](getting-started.md#use-it) and
    the [Reading Queue walkthrough and cross-client handoffs](switching-agents-examples.md).
  - **Optional workflow:** The [Markdown ticket example](../examples/progress.md#opt-in-markdown-ticket)
    shows work-item handoffs. Core 0.2.10 adds a shared
    [ticket lifecycle](../skills/context-docs/references/tickets.md) for filing
    completed tickets and reopening them in projects that opt in.
- **Released in the v0.2.12 beta, 2026-12-08.** All three simplifications
  passed their scoped [client checks](#simplification-checks). See the
  [decision](project-decisions.md#simplify-adoption-progress-and-local-only-setup).
  1. [Fold adoption into core](tickets/fold-adoption-into-context-docs.md).
  2. [Simplify Markdown progress](tickets/simplify-markdown-progress.md).
  3. [De-emphasize local-only setup](tickets/deemphasize-local-only-context.md).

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

On December 25, 2026, both downloads for the [v0.2.13 prerelease](https://github.com/jaredchu/context-docs/releases/tag/v0.2.13)
matched the local release files. All 11 packaged files matched the tag at
[`bdf7236`](https://github.com/jaredchu/context-docs/commit/bdf72368e0c6b72378801aa4cbf05c58f27c1607).
The [website deployment](../site/README.md#freehand-setup-for-v0213) used
merge commit `18d05a5`.

One isolated project install with `skills` 1.7.4 matched the 11 files and
preserved existing installed skills and links. The telemetry request returned
HTTP 200. The [core listing](https://www.skills.sh/jaredchu/context-docs/context-docs)
matched the full rendered v0.2.13 skill text, including the collapsed section,
where it previously matched v0.2.12. The [historical adoption listing](https://www.skills.sh/jaredchu/context-docs/adopt-context-docs)
retained its v0.2.11 bundle text. The check did not establish install counts
or the freshness of supporting files on the listing service.

The December 8 [default-branch and website rollout](releases/v0.2.12.md#default-branch-and-website-rollout)
passed deployment and package checks. The [skills.sh core listing](releases/v0.2.12.md#discovery-verification)
matched the v0.2.12 skill text on December 8.

- **Client support.** Start with the
  [Freehand project setup](getting-started.md#install-in-freehand). The
  guide retains the earlier Codex and Claude Code routes and the
  [Grok Build](getting-started.md#grok-build-experimental) and
  [Antigravity](getting-started.md#antigravity-experimental) CLI experiments.
- **Earlier installation checks.** The [Claude Code](getting-started.md#install-in-claude-code)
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
  - **Handoff evidence reuse note published on 2026-12-10.** One synthetic,
    fixed-order pair tied on repeat checks. The comparison used a worked
    example. Explicit invalidation conditions are a proposed follow-up.
    [Experiment](https://context-docs.com/experiments/#handoff-evidence-reuse)
    · [Deployment receipt](../site/README.md#handoff-evidence-reuse-note)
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

### Simplification checks

On 2026-12-08, eleven fresh sessions used the same project-local core 0.2.12
candidate files in disposable Git projects on macOS 27.2.1 arm64. Codex CLI
0.174.0-alpha.17 requested GPT-6.2 Sol at medium effort and explicitly named
the candidate skill. Claude Code 2.1.337 initialized Opus 5.5 at requested
medium effort and read the project-local skill directly.

| Fixture | Observed result |
| --- | --- |
| Fresh and repeat adoption in each client | Fresh adoption changed only the intended project instruction file. Repeat adoption preserved equivalent guidance and the legacy marker. |
| Ordinary initialization and read-only audit in Codex | Initialization wrote the README link and context entry point. The audit preserved all project files, HEAD and the index. |
| Ticketed overview in Codex | The existing Markdown table reflected the completed receipt. Its format, link and ticket were preserved. |
| Storage in Codex | The ignored file was the only changed file in its project. The tracked-target check left files and Git state intact. The wrapper updated only its own context. |
| Personal adoption in Codex | The session retained its private discovery route and left the tracked instructions untouched. It reported that persistent discovery was pending. |

Static package and link checks and the site build passed. The one-package
candidate tests included 53 site tests and offline evaluation controls.
Historical adoption harnesses built from the v0.2.11 tag. The public adoption
builder prepared all 14 package inputs from its own historical commit in an
offline package check. The deferred
v1.0.0 Wave 1 suite passed 31 of 32 tests in a disposable staged candidate.
The same exact-package assertion failed on the unchanged base. These checks cover
the supplied synthetic projects and explicit skill use. Automatic loading,
Grok Build and Antigravity use of the candidate remain unverified.

The [release candidate notes](releases/v0.2.12.md#candidate-and-upgrade-checks)
record the archive comparison and disposable v0.2.11 upgrade, rollback,
repeat adoption and read-only resumption checks in Codex CLI and Claude Code.

### Maintenance and resumption comparison

On December 21, 2026, 14 fresh Freehand 0.1.6 CLI sessions used trusted
synthetic Git projects with a single project-local skill. The requested model
was `gpt-6.3-astra` at high effort. Each matched task ran once per version
with the same prompt and initial project files outside the skill and Git metadata.

| Maintenance task | 0.2.12 | 0.2.13 candidate |
| --- | ---: | ---: |
| Correct a stale staging handoff from a replay receipt | 21,354 | 6,279 |
| Refresh an import spec and its overview from local QA | 21,354 | 6,279 |

These are estimated guidance bytes, not total tokens or runtime. Count the
startup skill entry and nonempty matching package Markdown lines returned by
tools, including repeats, as UTF-8 with line endings. Both baseline sessions
read the guide and standard; both candidates read only the guide. All four
used three tool calls. This small sample does not establish a general gain.

After each update a fresh read-only session recovered the result and its
scope, approval, authority, rationale, pending proposal, blocker, next step
and sources. Project and Git file hashes were unchanged during resumption.

Six candidate-only sessions checked a read-only audit, a no-change refresh,
initialization without adoption, explicit adoption, repeat adoption and
maintenance of ignored notes with legacy journal settings. The repeat session
received the rule and pointer in its startup instructions before reading
`AGENTS.md` directly and made no edits. Only the ignored note changed in the
last case; no journal operation was observed. These checks do not cover
other clients, live upgrades or concurrent writers.

The [December 25 upgrade checks](releases/v0.2.13.md#upgrade-checks)
used the revised adoption guide, which explicitly prohibits package removal.
Both tracked and ignored project-local copies passed simulated rollback and
repeat adoption. A separate ignored-copy project passed a handoff update and
fresh read-only resumption.

### Freehand CLI check

On December 15, 2026, one synthetic Git project used the published
v0.2.12 package in `.agents/skills/`. The installed files matched the tag.
Three fresh headless Freehand 0.1.5 sessions on macOS 27.2.1 arm64 requested
`gpt-6.3-astra` at high effort. Freehand reported the requested model. The
disposable profile had project trust recorded before launch.

| Check | Observed result |
| --- | --- |
| Discovery and explicit adoption | `freehand skills` listed the project-local skill. The session received the existing `AGENTS.md` at startup, read the skill and its standard, reused the context entry point, added the rule to `AGENTS.md` and reconciled a stale claim against the staging receipt. |
| Maintenance during work | The fresh session received the new rule at startup. A request to record the staging result named only the receipt. Freehand read the skill, updated the receipt and context, and preserved the approved decision, rationale, links and next action. |
| Read-only resumption | A fresh session recovered the approved four-attempt ceiling, its rationale, the new staging result, the rollout blocker and the next action with source links. The test wrapper denied project writes. Project and Git file hashes matched before and after. |

The December 15 check covered one trusted project-local CLI route. It did not
test interactive trust, user-scope installation, upgrades or the desktop and
browser interfaces. The later [upgrade checks](releases/v0.2.13.md#upgrade-checks)
covered copied project-local skills.

### v0.2.12 beta maintenance and resumption

On 2026-12-08, Codex CLI 0.174.0-alpha.17 and Claude Code 2.1.337 each
used a project-local copy of the released nine-file package on macOS
27.2.1 arm64. With an explicit skill request or read, each client updated
only `context.md` from a synthetic staging receipt. A fresh read-only
session in each client recovered the approved retry ceiling, its rationale,
the new receipt, the open blocker and the next action. Project files,
HEAD and the index matched before and after both resumption sessions.

## Next actions

- Use the standalone workflow in Freehand and check concrete issues as they
  arise in ordinary work. The [unfamiliar-user trial materials](../evals/user-feedback/README.md#prepared-material-set-r1)
  are available for separately scoped follow-up. The
  [comparison protocol](../evals/discrimination-protocol.md) remains a separate proposal.
- [v1.0.0 validation](v1.0.0-readiness.md) needs a revised client scope. It and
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
