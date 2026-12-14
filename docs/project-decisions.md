# Project decision history

Historical decisions and their recorded authority, moved from the context entry
point on 2026-10-09. Past release and installation approvals apply to those events;
they do not approve a new release or a different destination. Current direction is
summarized in [project context](project-context.md).

Approved by the project owner in the founding request on September 26, 2026:

- Publish an open-source project under `jaredchu` named `context-docs`.
- Begin with a reusable context standard and maintenance skill.
- Keep Markdown/Git authoritative and cloud integrations optional for later.

Initial implementation choices: MIT license; skill at `skills/context-docs`;
experimental version 0.1.0 at launch; no runtime dependencies. These are choices
made while implementing the authorized first version, not additional attributed
owner quotes.

On September 27 the owner accepted the proposed eight-task, two-condition,
three-attempt evaluation. Harbor is the selected execution framework; evaluation
dependencies were separate from the then instruction-only skill package.

On September 27 the owner clarified that retained content, documentation accuracy
and consistency are the product goals. Speed and concision are secondary diagnostics.
Future comparisons should include scattered, stale or missing documentation and
measure the resulting record and fresh readers' supported answers. This clarification
does not change the already executed studies or their frozen acceptance criteria.

On September 28 the owner delegated authority to contribute changes to this
repository directly, including commits and pushes to branches. That delegation
covers contribution mechanics; it does not approve new product claims. Changes
made under it are recorded as ordinary implementation choices, and proposals
still need owner acceptance.

On September 28 the owner accepted a bounded paired native comparison: fresh
CSV/state-update cases, identical requests with and without the skills, and two
attempts per condition. The [frozen design](../evals/claude-code/paired-protocol.md)
records the implementation choices and decision rule. It does not authorize a merge.

On September 28 the owner approved merging PR #1 after reviewing the guarded
follow-up and its experimental-support recommendation. The merge retains the
documented factual limitations and does not establish general reliability.

On September 28 the owner authorized implementing an optional JSONL event-journal
pilot, keeping Markdown as curated context and evaluating usefulness during real
work. Its CLI, schema and three-session trial procedure are implementation choices,
not an approved universal logging requirement.

The owner subsequently authorized proceeding with the three-session live trial
in this repository. The temporary project instruction and tracking layout are
implementation choices; this does not mandate logging for skill adopters.

The owner then clarified the logging objective: record events efficiently so their
history is available when needed. Better current context, routine handoff speed
and context savings are not acceptance criteria for logging. This supersedes the
assistant's inference that the context-retrieval trial justified ending useful
event capture; it does not rescore earlier tests or prove logging reliability.

The owner added three logging requirements: include actual Claude testing and
evaluation, make updates compatible with already adopted Context Docs projects,
and establish whether additional logging is necessary alongside Markdown/Git.
The third question takes priority over assuming a separate JSONL store is needed.
The owner also identified projects without Git or with infrequent commits as
logging use cases. Evaluate event preservation there without assuming JSONL is
necessary: Markdown history can also survive independently of commits.
Concrete comparison and upgrade criteria are recorded in the
[journal requirements](event-journal-pilot.md#requirements-before-broader-integration).

The owner then authorized the minimal opt-in integration: package the helper with
the owning skill, leave logging off by default, exercise real incremental capture
in Claude and Codex, and verify upgrade/repeat/audit/disable preservation. The
settings and version increments are implementation choices within that scope.

On September 28 the owner authorized publishing the experimental v0.1.3 release,
including the merged Claude work, upgrading local global skills and enabling
logging. This repository opts in through its existing AGENTS.md section, with
CLAUDE.md importing that file; other projects keep their existing settings.

On September 29 the owner approved an opt-in auto preference: enable logging only
when no explicit project setting exists and Git confirms the project is outside
a repository. Explicit off/on settings win; unknown Git status leaves settings
unchanged. Save enablement in project instructions and preserve it if Git is later
added. This is setup convenience, not a decision that every non-Git project needs
logging. The preference line and read-only policy helper are implementation choices.

On September 29 the owner approved visible README credit for Codex as the primary
AI development contributor, with Jared Chu as creator/maintainer and Claude also
credited. The [former repository policy](https://github.com/jaredchu/context-docs/blob/bd7e0d3918ded9256b5f4bbf8c159f81ad25cf5c/CONTRIBUTING.md#commit-attribution)
used Codex's co-author trailer for assisted commits and preserved human authorship
and existing history. The trailer format was verified against
[OpenAI's Codex implementation](https://github.com/openai/codex/blob/9946da9af1829410271f6b76f9159961f7281e0a/codex-rs/ext/git-attribution/src/world_state.rs)
on September 29, 2026. Contributor-graph placement was unverified.

The October 9 collaboration arrangement followed an owner request. Its
project-relevant principles were task-fit assignments,
one owner per change and focused counterpart review for substantive changes,
with proportionate checks for routine edits. The October 10 coordination rules
below retain the project-relevant principles. Tool-specific operator preferences
are not public contributor requirements; these summaries do not establish that
any particular tool participated in a past change.


On October 9 the owner requested that Context Docs choose what to retain according
to different project types after reviewing local-development clutter in this
repository. Audience, destination and lasting usefulness are the implementation
criteria; public/private/personal examples guide judgment rather than mandating
new folder layouts. The owner also agreed to cleanup before release. This does
not authorize rewriting published Git history or publishing the new release.

The [September 28 Claude handoff](handoff-2026-09-28-claude-code.md) retains its
then-open harness decisions and recommendations. Later
[native protocols and results](../evals/claude-code/README.md) record the executed
conditions; the handoff's pre-execution status is historical. Cross-machine
installed-path portability remains unestablished.

On October 10, 2026, the owner clarified the intended audience: people who do not know
how to save project context and want to maintain it better with the least effort
possible, rather than people who already manage context well. This establishes
accessible setup and low ongoing manual effort as product goals alongside useful,
accurate retained knowledge. For implementation and evaluation, distinguish user
learning, organization, prompting and correction effort from model runtime, token
use or document length. Comparisons with competent ordinary maintenance remain
quality diagnostics, not a requirement to outperform an expert workflow. Existing
frozen criteria, scores and factual failures remain unchanged; no reduction in
intended users' effort has been demonstrated by this clarification alone.

The owner refined coordination on October 10 to include bounded assignments
with clear editable scope and expected evidence, one writer per change, findings-only
reviewers and implementation-owner validation. Review is limited to one initial
pass and one focused follow-up for material fixes; unresolved issues must be
reported rather than triggering a loop. Small changes need proportionate checks,
while consequential changes receive focused review against specific risks.
The [repository working rules](../AGENTS.md#agent-working-rules) own the current
contributor requirements. These project-level principles do not prescribe a
maintainer's personal tooling or establish model participation in earlier work.

On October 10, 2026, the owner requested an explicit local-only context option in
both skills and the user guide, with checks for ignored files, already tracked
context and copying into shared docs. Existing setups and saved studies must be
preserved. Local-only is opt-in Git exclusion; it does not retroactively remove
tracked history or establish confidentiality. Example paths and verification
procedures are implementation choices documented in the
[packaged guide](../skills/context-docs/references/local-only.md).

The owner then identified Git-ignored context as a clearer use case for logging:
retaining history while current context changes without commits. This clarifies
the optional journal's purpose, without enabling it or changing existing setups.
It is a proposed use case, not a newly measured benefit or a claim that selected
event records preserve complete document versions.

The owner then requested implementing auto logging for local-only context inside
Git projects, respecting explicit settings and verifying ignored, untracked
context and journal paths. Update both skills and the guide, add regression tests,
and preserve saved study artifacts. This extends an already opted-in preference;
it does not enable logging for all local-only setups or authorize moving records,
changing global settings or publishing a release.

On October 10, 2026, the owner requested crediting Claude on every commit it
helped implement, validate or review, alongside the existing Codex attribution
rule. The policy counted completed validation and review without file edits and
preserved human authorship, existing co-author trailers and published history.
The [former repository policy](https://github.com/jaredchu/context-docs/blob/bd7e0d3918ded9256b5f4bbf8c159f81ad25cf5c/CONTRIBUTING.md#commit-attribution)
records the exact trailers and the project-selected Claude name. The owner
retired these repository rules on December 1, 2026, as AI commit credit moved
to the shared opt-in Agents Collab workflow.

## Codex plugin runtime deferral

On October 18, 2026, the owner requested: "Record the Codex plugin runtime deferral
and keep standalone v0.2.5 as the everyday-use path."

Defer Codex plugin activation and runtime validation. Keep using installed
standalone experimental v0.2.5 (core 0.2.5, adoption 0.1.14). Preserve the frozen
candidate, [qualified runtime results](../evals/packaging/plugin-runtime-2026-10-18/README.md)
and [non-model diagnostic](../evals/packaging/codex-route-diagnostic-2026-10-18/README.md).
Claude's focused journey passed; Codex discovery and one command route were
verified, while active plugin registration and execution remain unverified.
The bounded read-only follow-up did not establish a supported disposable
activation route under the preservation constraints. This is a verification
limit, not proof that such a route cannot exist.

This decision authorizes recording the deferral only. Preserve installed skills,
setups, credentials and saved studies. No activation, model reruns, installation,
submission or publication is selected; reopening the work needs a new owner request.

## Cursor compatibility review

On October 23, 2026, the owner requested independent Astra and Fable
reviews at High reasoning. No Cursor installation or launch was authorized.

Keep Cursor **not evaluated** and defer advertised support pending native evidence.
Both reviewers recommend a bounded synthetic probe using the unchanged standalone
skills, with separate claims for CLI and desktop. Cursor documents
[Agent Skills](https://cursor.com/docs/skills) and
[AGENTS.md](https://cursor.com/docs/rules) compatibility; that does not establish
Context Docs discovery, instruction loading or runtime behavior. No skill change,
plugin, release or native Cursor test is selected by this record.

The original review and plan record, kept outside this repository under evidence
ID `cursor-compatibility-2026-10-23`, retains original reviews, model provenance,
dated sources, environment requirements and a proposed seven-session journey.
Those restricted records are not public evaluation evidence; the proposal grants
no installation, launch, authentication, spending or test-execution authority.

*Later status: the November 17 [experimental Cursor CLI support](#experimental-cursor-cli-support)
decision supersedes "not evaluated" for the CLI only.*

## Deployment record commits

On October 23, 2026, the owner clarified that verification-record commits do
not require another deployment. Keep the actual deployed SHA and receipt when
later commits only record evidence or context. The
[deployment checklist](../site/README.md#deployment-checklist) owns the
output/behavior change check, verification steps and explicit-rerun exception.
CI can still build documentation-only commits without publishing.
This documentation decision authorizes neither deployment nor a Cursor launch.

## Cursor support postponement

On October 24, 2026, the owner postponed Cursor support and redirected work to
independent Astra/Fable research into context-management skills and tools compared
with Context Docs. Preserve the earlier reviews and proposed testing plan as
historical evidence; no local or remote native test, installation or launch is
selected. Cursor remains not evaluated.

The owner selected **prepare a preview first** when asked about publishing the
research. The public [comparison summary](context-management-comparison.md)
records scope, method and limits; detailed original reports remain privately
retained under evidence ID `context-management-landscape-2026-10-24`. The owner's
follow-ups make the central questions explicit: why Context Docs when native
features already exist, its advantages/disadvantages, intended users, project
types and appropriate workflows. This task grants no website publication.

After the research and preview commits, the owner authorized deploying `main` at
`9b6ee38`. The October 24 [deployment verification](../site/README.md#latest-deployment)
confirms publication and nine matching live public files. This later authorization
supersedes the preview-only publication boundary for this website build; Cursor
support and native testing remain postponed.

*Later status: the November 17 [experimental Cursor CLI support](#experimental-cursor-cli-support)
decision supersedes this postponement for the CLI only.*

## Website cleanup preview

On October 25, 2026, the owner selected targeted website cleanup and a local
preview after two independent review rounds. Preserve the distinction between
factual corrections, heuristic UX suggestions and deferred redesign.
The [review follow-up](context-management-comparison.md#review-follow-up-preview)
records scope and limits. The initial preview authorization included no deployment
or Cursor installation/launch; the live source then remained `9b6ee38`.

After the preview and review-record commits, the owner authorized deploying
`main` at `c2414d4`. The October 25
[deployment verification](../site/README.md#latest-deployment) confirms successful
publication and nine matching live public files. This authorization applies to
the selected website build; Cursor support and native testing remain postponed.

## Runnable worked example

On October 25, 2026, the owner requested a separate runnable, auto-deployable
GitHub example with a Cloudflare demo and detailed website instructions. The
owner confirmed Reading Queue in `jaredchu/context-docs-example-reading-queue`
and selected publication of the walkthrough after validation. The owner also
clarified that steps need prompts and should demonstrate ordinary follow-up
requests without naming Context Docs each time.

The team selected Workers static assets and D1, a disposable browser sandbox,
and a baseline-to-JSON-export teaching change. R2 is unnecessary for URL records.
These implementation choices do not add infrastructure to the skill packages,
resume the broad readiness campaign or authorize Cursor work.

The [example summary](reading-queue-example.md) owns current publication and
verification status; the website template owns the detailed public walkthrough.
Use the normal deployment checklist and preserve the distinction between
authored instructions, observed application checks and native agent evidence.
Keep account configuration, credential lifecycle and detailed receipts in
private operator notes. This historical task authorization is not permission for
people who clone or fork the example to deploy from their own accounts.

## Refresh recording and publication boundary

On October 26, 2026, after independent reviews identified a cycle of refreshing,
recording and publishing unchanged state, the owner requested consolidating the
website evidence, removing tests that pin bookkeeping and adding a stop rule.
That preparation task authorized local edits and validation, with deployment deferred.
The owner subsequently authorized deploying `e8ace0c`, recording its receipt and
updating context, then stopping. The [deployment summary](../site/README.md#latest-deployment)
records the completed publication; no further refresh/publication cycle is selected.

For routine refreshes, report the checked scope, result and material limits in
chat. If no durable update is needed, stop without creating observation reports,
journal events, commits or website announcements merely to record that result.
Existing guidance already supports leaving files unchanged; this project rule
does not change either installable skill or require a new release.

Keep deployment receipts and repeated no-change observations in their record
role. Website updates should improve instructions or explain a materially new
finding or decision; unchanged checks alone create no publication requirement.
Explicit owner requests to record or publish still apply, but authorization does
not establish new evidence or user benefit. Explain that distinction when
proposing work rather than suggesting another recording/publication cycle.

Preserve existing Git history, original studies and private evidence. Keep the
[deployment checklist](../site/README.md#deployment-checklist) for authorized
publication; record-only follow-ups do not require another deployment.

## Workers Static Assets and automatic website deployment

On November 9, 2026, the owner requested migrating `context-docs.com` from GitHub
Pages to Workers Static Assets and setting up automatic deployment. This
supersedes manual-only website publication for relevant pushes to `main`.
Pull requests validate without publishing. The workflow tests and builds the
public allowlist, then deploys that same artifact with dedicated CI credentials.
Production jobs are serialized; superseded site output/configuration is skipped,
while unchanged record-only successors do not prevent a pending deployment.
Deployment records and `site/README.md` are excluded from the site path filters.

The [deployment instructions](../site/README.md#deployment) own triggers and
credential requirements; the [latest deployment](../site/README.md#latest-deployment)
owns the verified cutover. Skill publication, installed upgrades and unrelated
services remain separate. Existing history and studies are preserved.

## Review follow-up and learner validation

On October 26, 2026, the owner accepted the combined review plan: simplify current
project context, prepare a small unfamiliar-user trial and deduplicate skill
instructions incrementally with preservation checks. The owner can provide
participants. Measure setup assistance, prompting, corrections and successful
fresh-session continuation; no human outcomes have been collected yet.

Keep controlled comparisons available for specific incremental-benefit questions,
without making a broad discrimination campaign the first step or treating a tie
against expert instructions as proof of no value. A fixed 400-word skill target,
merging the two skills, relocating evaluations and publishing a plugin are not
selected by this plan. Preserve original studies, failures, existing installations
and deferred Cursor/plugin work. The [trial packet](../evals/user-feedback/README.md)
sets out the bounded procedure; participant counts and study design are coordinator
choices, not owner quotations. This approval authorizes local preparation and
validation, not participant outreach, publication, deployment or installed upgrades.

## Public project context boundary

On November 7, 2026, the owner directed this public open-source repository
to retain professional project knowledge and general contributor safeguards,
while keeping personal operator workflows outside it. The current instructions
therefore use model-neutral working/review rules; current context describes
published and candidate versions without depending on an operator's installation.

Original operator-policy and coordination passages were preserved separately
under record ID `public-context-separation-2026-11-07` before these public
summaries were prepared. Their useful project-level rationale remains here.
Frozen evaluations, historical journal events, Git history, contribution credit
and the installable skills' support for other private projects are unchanged.
This local documentation cleanup grants no publication, deployment or upgrade.

## Examples collection and coding-agent switching

On November 7, 2026, the owner approved an `/examples/` collection, moving the
Reading Queue walkthrough to `/examples/reading-queue/` with a permanent redirect
from `/reading-queue/`, and separate `/examples/switching-codex-claude/` and
`/examples/switching-claude-codex/` cases. The owner then requested implementation
and permitted new public example projects. The implementation reuses the existing
Reading Queue project with a dedicated starter snapshot, so no new public
repository or deployed application is necessary.

Present switching as a concrete use of the existing maintained-Markdown workflow,
with a supporting homepage mention and direction-specific guides. Shared files,
loaded instructions, freshness and explicit writer handoff remain conditions;
this does not transfer native memory or runtime state. The
[example record](switching-agents-examples.md) links the authored material and
bounded native checks. Existing skill versions, historical tutorial tags,
application deployment and unrelated postponed validation work remain separate.

## Local handoff and troubleshooting documentation

On November 11, 2026, the owner selected two documentation improvements after
review: a short first-handoff exercise and a read-only troubleshooting prompt.
The following design details are coordinator implementation choices applying
that review, retained privately as `context-mode-adapt-review-2026-11-11`;
this entry is the public-facing summary of scope and limits.
Keep them in the existing README/usage guide and reuse the synthetic maintenance
scenario. The exercise asks for source citations and keeps expected answers in
the human checklist; its interpretation is limited to directed note reading.
The diagnostic must still work when skill evidence is unavailable, distinguish installed files
from configured or observed loading, respect local-only context, and stop at a
chat report with suggested repairs.

The owner explicitly requested a local preview for review and withheld
publication. This selects no skill/version change, runtime, integration,
installation, native/newcomer trial or broader evaluation campaign. Draft and
static checks establish documentation properties only. The frozen r1 materials
and earlier evidence retain their original scope. The
[usage guide](getting-started.md#verify-a-resumed-session) owns the current verification and
troubleshooting instructions. The [preview record](../site/README.md#local-handoff-and-troubleshooting-preview)
retains the local preview and its checks.

On November 12 the owner subsequently authorized merging the reviewed branch
into `main` and deploying the website, while continuing to withhold a release.
The [deployment summary](../site/README.md#latest-deployment) owns the resulting
source, verification and unchanged-rendering qualification. This later authority
supersedes the local-preview boundary for that merge and website deployment only.

Later on November 12, the owner approved simplifying the local documentation
preview after a bounded agent-only probe and independent review. Replace the
standalone synthetic handoff exercise with a short optional read-only verification
prompt under Resume, using the existing Reading Queue walkthrough for rehearsal.
Retain the complete troubleshooting prompt as an optional fallback, collapsed on
the website, while reducing repeated framing and suggesting the ordinary audit
when available. The prompt's access limits and read-only constraints remain intact.
This supersedes the original exercise design above, without changing the core
skills, versions or frozen evidence. It is an editorial choice; human usefulness
or superior recovery is not established. After final review, the owner authorized
a local commit of the changes and related context. The earlier deployment
authority did not authorize publishing this revision. The owner subsequently
requested pushing both reviewed commits and deploying the website. That request
authorizes this website publication and related deployment records, while release
publication remains withheld. The [deployment summary](../site/README.md#latest-deployment)
owns the resulting source and verification.

<a id="experimental-cursor-cli-support"></a>
## Experimental Cursor support

*Superseded on December 1, 2026 by [experimental Grok Build support](#experimental-grok-build-support).*

The owner authorized Cursor Free compatibility testing, to stop if quota ran out
and to incur no paid usage. A bounded trial ran on November 17, 2026. The owner
then asked to add experimental Cursor CLI support, keep its test limitations
clear and keep the changes local for review.

The [trial record](../evals/cursor/2026-11-17-free/README.md) (evidence ID
`cursor-free-compat-2026-11-17`) retains seven print-mode sessions, one failed
model attempt, the unmet direct-read loading criterion for adoption, mixed CLI
builds and client side effects. An earlier independent review of the saved test
evidence passed with no material findings; it did not review the current support
patch. Raw evidence remains private; the public record is a derived
extract.

The owner subsequently clarified the label: **experimental Cursor support,
validated through the CLI; editor not separately tested**, and authorized
updating the docs and website, committing, pushing and deploying, with no new
release. Cursor documents the [same rules system and modes](https://cursor.com/docs/cli/using)
for CLI and editor, along with [Agent Skills](https://cursor.com/docs/skills).
Expected editor compatibility rests on those documented mechanisms; it is not
a separate editor test or a guarantee of identical behavior.

Decision: document **Cursor** as experimental, using the unchanged
standard skills with no adapter, plugin, skill change or new release. Prefer
reusing an existing installation in a directory Cursor documents. Describe a
first installation in Cursor's own directory as documented but untested. Do not
advertise loading, fresh installation, interactive use or desktop behavior as
verified. This supersedes the October 23 "not evaluated" status and the
October 24 support postponement. Those entries remain as dated history.
Validation remains limited to the CLI; the editor was not separately tested,
and cloud agents remain not evaluated. The Codex
plugin runtime deferral and broad v1.0.0 campaign stay deferred, and the
Codex/Claude studies and switching walkthroughs are not extended to Cursor.

The initial request authorized local documentation, evidence and website-source
edits for review only. The owner subsequently authorized committing and pushing
the reviewed changes and deploying the website, explicitly withholding a new
release. Reviewed source `b9504c1` is pushed and deployed; the
[deployment summary](../site/README.md#latest-deployment) owns verification.
The support-patch review passed after repairing the clone-failure installation
path. Installed upgrades and further model trials remain separate actions;
published skill versions and release tags are unchanged.

The owner-approved broader support label is pushed and deployed from `2efde55`.
Independent source review, static/site checks, artifact/live parity and changed-page
desktop/mobile checks pass; the [deployment summary](../site/README.md#latest-deployment)
owns identities and limits. This wording clarification adds no editor trial or
release, and preserves the original trial evidence and installation commands.

## Provisional Antigravity guidance

On November 17, 2026, the owner requested an Antigravity CLI compatibility check
and support preparation. That initial request authorized a bounded trial and local
source changes; commits, pushes, deployment, releases, installed-skill changes and
global settings changes were outside its scope.

The [trial](../evals/antigravity/2026-11-17/README.md) used unchanged core 0.2.7 and
adoption 0.1.16 in project `.agents/skills/`. Native slash expansion and core skill
reads were observed. Adoption, refresh and audit did not complete in the restricted
headless conditions, although later cases demonstrate useful file operations.
These results do not establish general incompatibility or an end-to-end adoption
workflow. The implementation therefore labels the [setup guidance](getting-started.md#antigravity-experimental)
**provisional**, preserves the failures and separates current Google documentation
from tested behavior. App, IDE and global placement remain untested.

The current patch adds documentation, evidence and website source only. No
adapter, plugin, skill or version change is selected. Source review is separate
from native compatibility evidence; prior Cursor support and publication remain intact.

The owner subsequently authorized blocker diagnosis and three scoped reruns,
using existing included quota with paid fallback disabled and keeping changes
local. The [follow-up record](../evals/antigravity/2026-11-17-scoped-rerun/README.md)
retains an additional denied-shell adoption control and the explicit Default-mode
permission amendment made before the scoped cases. Original evidence is immutable.
The successful control and timed-out scoped adoption keep the guidance provisional;
no skill/version change or general compatibility conclusion follows. The
read-only helper and fixture permission note are evaluation controls, not product
requirements. Further native attempts and publication require separate authorization.

The owner then requested a longer timeout for one fresh adoption and one fresh
search-enabled refresh, with no paid usage and all changes local. The
[600-second follow-up](../evals/antigravity/2026-11-17-long-timeout/README.md)
retains the previous tasks, facts, model, skills and effective scoped permissions.
Both cases met their behavioral criteria, but automatic loading, direct adoption
file reading in the adoption case and repeatability remain unestablished. The
report also retains the refresh final's unsupported link-verification claim.
This evidence keeps setup provisional and adds no publication or further-run authority.

The owner subsequently authorized committing and pushing the reviewed Antigravity
support changes and deploying the website, keeping the test limitations clear and
creating no new release. Reviewed source `712c31f` is pushed and deployed;
the [deployment summary](../site/README.md#latest-deployment) records CI,
artifact/live parity and desktop/mobile verification. This publishes the existing
qualified guidance and evidence; it adds no native trial, skill/version change or
App/IDE claim. Further native attempts and installed-package changes remain
separate decisions.

## Experimental Antigravity support

The owner selected **experimental Antigravity support, validated through CLI;
App and IDE not separately tested**, aligning the qualification with Cursor.
This supersedes the earlier provisional support label. The existing behavioral
passes support that bounded label; they do not establish automatic instruction
loading, a repeatable adoption-to-refresh chain or general reliability. Earlier
incomplete attempts and the refresh final's unsupported link-verification claim
remain in the immutable reports.

The owner authorized committing and pushing the reviewed wording and deploying
the website, with no new release. Installation commands, skill packages and
versions remain unchanged. This clarification adds no native trial or App/IDE
validation. The earlier provisional decision and deployment retain their
historical scope.

The label update is pushed and deployed from `4093383`. Independent source review,
CI, artifact/live comparisons and desktop/mobile checks pass; the
[deployment receipt](../site/README.md#earlier-antigravity-label-deployment) records identities and
verification limits. No release or tag changed.

## Markdown tickets remain docs-only

Superseded by the [opt-in ticket lifecycle](#opt-in-markdown-ticket-lifecycle).
The decision and pilot evidence below describe the earlier docs-only approach.

On November 25, 2026, the owner decided to keep Markdown tickets as an
[opt-in documentation example](../examples/progress.md#opt-in-markdown-ticket).
Use the existing progress view as the entry point, and keep each work item's
status, blocker and next action in its ticket or existing issue.

The [plugin documentation pilot](tickets/clarify-plugin-candidate-installation.md#handoff-check)
recovered the next edit, completion checks and scope. The
[deployment pilot](tickets/verify-a441129-website-deployment.md#handoff-check)
recovered an updated blocker and next action after the ticket alone changed.
Its first reader repeated a wrong artifact name from the ticket. All three
sessions were directed and read-only. Discovery during ordinary work, ongoing
maintenance effort and savings over an inline next action remain unmeasured.

Reconsider skill guidance if projects that already opt in repeatedly see agents
miss a linked ticket, copy its status into the progress view, or leave its blocker
or next action stale. A focused handoff check should show that a short on-demand
reference fixes the observed failure while keeping routine reads and status
updates focused. Any such guidance would apply only where the project already
uses tickets or its owner asks to use them.

## Opt-in Markdown ticket lifecycle

On November 26, 2026, the owner agreed to put the
[shared ticket lifecycle](../skills/context-docs/references/tickets.md) in the
core skill so projects can reuse it through their existing Context Docs
instructions. It applies to projects that already use Markdown tickets or
explicitly request them. The progress view still links to the ticket that owns
the work. Filing completed tickets in `done/` is available on request or when
the project already uses that convention. The prior pilot limits still apply.

## Retire optional JSONL event capture

On November 25, 2026, the owner asked to remove the optional JSONL journal and
clean up the project. The unreleased source retires the journal helper and
auto preference from the installable skills. Current context stays in Markdown.
The prior JSONL files, published bundles and evaluation evidence retain their
historical scope. For projects that used the feature, the
[upgrade note](getting-started.md#older-jsonl-journal-setups) explains how to
keep their records and retire obsolete settings.

## Experimental Grok Build support

On December 1, 2026, the owner asked to replace Cursor with Grok Build in the
current support guidance and identified `grok` as the CLI to use. The
[setup guide](getting-started.md#grok-build-experimental) uses the existing
v0.2.10 bundle and its standard skill folders. The
[CLI check](../evals/grok-build/2026-12-01/README.md) records the tested
installation, project trust and workflow boundaries. Earlier Cursor evaluations
and release records retain their historical scope.

## Simplify adoption, progress and local-only setup

On December 8, 2026, the owner approved three tickets to be processed in order,
following the project's preference for workflows only as complex as their
acceptance checks require:

1. [Fold adoption into Context Docs](tickets/fold-adoption-into-context-docs.md).
   Explicit adoption becomes an operation of the core skill, and the separate
   `adopt-context-docs` package leaves the next bundle. Adoption keeps one
   maintenance rule and one entry-point pointer in the instructions the client
   uses and stops creating dated markers. Existing markers, dates, equivalent
   instructions and context paths are preserved. Audits stay read-only, and
   ordinary initialization adds no persistent setup. The published v0.2.11 route
   and its evidence stay available.
2. [Simplify Markdown progress](tickets/simplify-markdown-progress.md). Progress
   visualization stops being a named workflow and an adoption default. The goal,
   relevant outcomes, blockers and next action stay findable in ordinary
   context; an existing inline or linked overview keeps its format. The opt-in
   Markdown ticket lifecycle is unchanged.
3. [De-emphasize local-only setup](tickets/deemphasize-local-only-context.md).
   Introductory material stops offering new Git-ignored setups. Concise
   compatibility guidance keeps existing ignored context working, and a
   separate wrapper project with its own notes is described for private context.

Publication, installed upgrades and live-client verification each need their
own authorization. Historical releases, examples and evaluation evidence retain
their original scope.

## Freehand-first support

On December 15, 2026, the owner selected Freehand as the primary client for
Context Docs as part of a move to using Freehand for everyday work. Focus
development, setup guidance and release verification on Freehand. Other
agents may work on a best-effort basis, with compatibility and coverage
limited to the results documented for each release.

The portable skill and project Markdown remain the basis for the workflow.
Keep earlier setup routes and evidence available for readers who use them.
The earlier multi-client [stable support proposal](v1.0.0-support.md) predates
this decision and will need a revised scope before stable validation.
