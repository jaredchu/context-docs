# Landing page

A static introduction for prospective Context Docs users. The Python standard-library
build reads installation commands and save/resume prompts from the root [README](../README.md), before/after
content from the [maintenance example](../examples/maintenance.md), and package
versions from their `VERSION` files. Edit those sources for shared content; edit
[index.html](index.html), [styles.css](styles.css) and [main.js](main.js) for presentation.

## Grok Build source update

The homepage and getting-started guide offer project-local Grok Build setup
from the [README's canonical command](../README.md#install-in-grok-build-experimental).
The earlier Cursor installation fragments still resolve, and the
[CLI handoff field note](../docs/evaluation-2026-11-30-cli-handoff.md) remains
available as historical evidence.

## Antigravity support label update

**Experimental Antigravity support, validated through CLI; App and IDE not
separately tested** is published from `4093383` after the owner's commit, push and
deployment authorization, with no new release. The patch preserves installation commands, previous anchors and
the original incomplete attempts, scoped-permission conditions, loading gaps and
final-answer accuracy limits. It adds no native compatibility trial. The
[Antigravity label deployment receipt](#earlier-antigravity-label-deployment)
records the verified wording update.
Static checks, all 51 site tests and the twenty-file build pass. Local Chrome
checks on the homepage, guide and comparison pass at 1440, 768, 390 and 320px,
including the experimental label and App/IDE limit, canonical commands,
keyboard/copy-stub behavior and no-JavaScript instructions. No page-wide overflow
or browser exception was observed. These are one-browser source-preview checks.

## Local Antigravity preview

**Published after local preparation.** The homepage and guide add always-visible provisional
Antigravity installation panels. The README owns their escaped, copyable command;
the existing Codex/Claude switch and Cursor panel are preserved. The comparison
page links the qualified guidance. The [scoped follow-up](../evals/antigravity/2026-11-17-scoped-rerun/README.md)
records mixed outcomes and preserves the [original evidence](../evals/antigravity/2026-11-17/README.md).
The denied-shell adoption control completed; the earlier scoped adoption timed
out. A [later attempt with a 600-second cap](../evals/antigravity/2026-11-17-long-timeout/README.md)
completed adoption in 160.531 seconds, within the former cap; timeout causality
and a repeatable end-to-end workflow remain unestablished.

Static repository checks, all 51 site tests and a twenty-file host build pass.
Local headless Chrome checks on the latest adoption-result wording passed
on the homepage, guide and comparison at
1440, 768, 390 and 320px, with the provisional qualifier visible, no page-wide
overflow or observed browser exceptions. The new command matches the canonical
README block; keyboard access, page-local stubbed copy feedback and no-JavaScript
instructions pass. The operating-system clipboard was untouched. These checks
cover one installed browser, not cross-browser or accessibility certification.
Source review and local browser checks are separate from native compatibility
evidence and live-site verification; [Latest deployment](#latest-deployment)
retains the deployed revision.

## Build and preview

From the repository root:

```sh
python3 -m unittest discover -s site -p 'test_*.py'
python3 site/build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory .local/site-dist
```

Open `http://localhost:8000`. The homepage setup section points to the Guide.
All Guide installation options are visible without JavaScript. JavaScript adds
agent selection and copy buttons. Clipboard failure
selects the text and gives manual-copy instructions. No external fonts, analytics,
tracking, cookies or application backend are included in the repository build.
Live delivery also has the owner-retained Cloudflare analytics injection described
in [Latest deployment](#latest-deployment).

The working build contains twenty-two explicitly allowed public files: eleven HTML
pages (ten canonical routes plus the old Reading Queue redirect fallback), eight
assets, `robots.txt`, `sitemap.xml` and the empty `.nojekyll` marker. The canonical
routes are `/`, `/getting-started/`, `/compare/`, `/examples/`,
`/examples/reading-queue/`, `/examples/switching-codex-claude/`,
`/examples/switching-claude-codex/`, `/experiments/`,
`/experiments/markdown-maintenance/` and `/experiments/public-project-docs/`.
The old `/reading-queue/` is excluded from the sitemap. The `.nojekyll` marker
dates from GitHub Pages hosting; artifact upload omits it, so twenty-one files would
be uploaded. The [latest deployment](#latest-deployment) records what is actually live. `build.py` renders every page before replacing the output, so a missing
or invalid new template leaves the previous artifact intact.
The [brand artwork](../assets/README.md) provides the canonical logo mark,
same-byte favicon and the SVG-authored workflow illustration. Selected asset
bytes are copied without transformation. The build
replaces its disposable output directory to prevent stale files being published.
It never copies the repository, context docs, journals, or evaluation exports.

In source, the [Examples page](examples.html) renders the selected fictional
CSV handoff and maintenance blocks. The [Guide](getting-started.html) keeps a
short note on existing progress views and the `#progress` anchor. The [Experiments index](experiments.html)
links earlier release checks to their original evidence. Old homepage
fragments provide links to the new destinations.

The [November 13 experiment page](experiment.html) presents the reviewed
[canonical report](../docs/evaluation-2026-11-13-markdown-maintenance.md). Its full
article text and score rows are checked for parity in `test_experiment.py`;
links open the portable evidence in GitHub rather than copying evaluation exports
into the website artifact. The homepage's evidence section links to the page.
The canonical report is included in both workflow path filters because the
presentation-parity tests read it. Scores and original studies are unchanged.

The [November 14 public-project experiment page](public-project-experiment.html)
presents the [reviewed report](../docs/evaluation-2026-11-14-public-project-docs.md)
with complete article/table parity checks. Source, grades and evidence remain in
GitHub; the site artifact does not copy evaluation JSON, context or journals.
The owner authorized publication without a new release. The latest deployment
section below records verified deployment separately from this preparation.

The [experiments index](experiments.html) (`/experiments/`) lists both reports
newest first, with short qualified summaries and links to each full report, its
Markdown source and its GitHub evidence. Every canonical page now shares one main
menu: Overview, Guide, Examples, Experiments, GitHub. Compare stays reachable from
page content and footers. Both report pages link back to the index outside their
unchanged articles. `test_build.py` checks the menu order, targets and current
markers on all ten canonical routes, plus the index cards, links and artifact boundary.
The index and shared navigation are deployed; the [latest deployment](#latest-deployment)
records the verified source, artifact and live checks.

The [comparison page](compare.html) is the canonical copy for the October 24
[research and fit preview](../docs/context-management-comparison.md). It uses the
shared stylesheet, requires no JavaScript, and links primary sources. The
sitemap includes `/compare/`; the landing page and guide link to it. The owner
authorized publication after preview preparation; the page is now
[live](https://context-docs.com/compare/) from the deployment recorded below.

Near “What you get,” the landing page also shows the three fenced blocks from
the [public demo source](../docs/outreach-v0.2.5.md): fictional work notes,
saved context and a fresh-session prompt. Edit that source to change the example;
the build escapes its text and publishes only the selected demo blocks. Draft
posting copy is retained in local operator notes.
The page labels it illustrative rather than an executed session or evaluation,
retains the experimental limits, and links to installation and evidence.
The workflow includes this public source in its build path filters. When this
was published, deployment was manual; see [Deployment](#deployment) for the
current main-branch auto-deploy.

The demo was deployed from `d8c624c` on October 19, 2026. The
[deployment record](../docs/website-demo-deployment-2026-10-19.json) verifies all
eight served files against the build and desktop/mobile rendering with JavaScript
disabled. No installed upgrade or new agent evaluation was part of deployment.

Through v0.2.11, both pages also showed the text tree from the public
[progress example](../examples/progress.md), with clickable source links outside
the diagram. The unreleased candidate source removes that promotion and the
build no longer reads the example; both pages keep a `#progress` anchor for old links.
The v0.2.3 paragraph below describes the published pages of that time.

The v0.2.3 copy explains concise overviews with linked evidence, retaining
meaningful outcomes, decisions, blockers, approval boundaries and existing layouts.
Both pages retain default inline adoption and everyday maintenance, and state the
qualified smoke result: Codex created and removed an extra temporary hash file,
failing strict write scope. Published v0.2.3 notes retain that qualification.
Explicit progress prompts remain optional; installation/upgrade alone changes no
project context.

The v0.2.4 release adds clear, direct sentences and consistent project terms within
authorized context edits, preserving conditions, uncertainty, rationale, evidence,
layouts and unrelated owner text without ASD-STE100 compliance. Both pages link
the release notes and previous v0.2.3 notes. They retain
the clarity smoke qualification: saved Markdown passes in both clients, while
Claude's final chat report adds an unsupported pronoun. These guided checks do
not establish comprehension gains or automatic everyday application. The
[preparation record](../docs/releases/v0.2.4-validation.json) records local checks
and previews with its original draft scope. The [publication record](../docs/releases/v0.2.4-publication.json)
confirms deployment from `73b15ac` and eight matching live public resources,
including released labels and the smoke qualification. Live verification checks
response bytes and metadata, not new browser rendering or user benefit.

The v0.2.5 release adds conditional shared-file coordination to both pages: assign
one writer before concurrent edits, hand ownership over explicitly, prefer narrow
edits and reread/reconcile after conflicts. It provides no locking or automatic
merge guarantee. Both pages retain Claude's second-mismatch reread failure and
Codex's corrected read-only checking error, without claiming simultaneous-write
safety. The [release notes](../docs/releases/v0.2.5.md) retain both qualifications.
The [preparation record](../docs/releases/v0.2.5-validation.json) keeps its original
draft scope and local previews. The [publication record](../docs/releases/v0.2.5-publication.json)
confirms deployment from `89c91f4` and eight matching live resources on October 18.
The uploaded artifact omits the empty `.nojekyll` marker; all eight served files
match the release build. Publication adds no installed upgrade or new native trial.

The v0.2.6 website update adds metadata selection, portable references and
less routine bookkeeping while preserving useful local knowledge and diagnostic
conditions. Both pages link the [release notes](../docs/releases/v0.2.6.md), retain
the previous v0.2.5 link, and show released experimental labels. The
[qualified smoke](../evals/content-filtering/smoke-0.2.6-2026-10-19/README.md)
passes visible saved-Markdown checks; Claude could not locate the unlinked private
note, so its incoming-note filtering remains untested. No automatic redaction,
secret scanner or general privacy guarantee is claimed. The
[preparation record](../docs/releases/v0.2.6-validation.json) owns local build and
preview checks with their original unpublished scope. The
[publication record](../docs/releases/v0.2.6-publication.json) verifies release and
deployment from `d74e69d`; all eight live public files match that build. Verification
checks HTTPS bytes and metadata, not a new live-browser rendering or agent trial.

The [getting-started template](getting-started.html) owns the beginner walkthrough.
Its installation commands, save/resume prompts, synthetic example and versions
come from the same canonical sources as the landing page. The detailed
[installation reference](../docs/getting-started.md) remains in the repository;
the site's refresh and local-only setup prompts are extracted from its public
sections. The site links to it for client settings and upgrades.
Repository context, local notes and journals never become build inputs.

## Examples collection and directed switching

The [examples index](examples.html) introduces three walkthroughs. The existing
[Reading Queue source](reading-queue.html) is served at `/examples/reading-queue/`
with its original IDs and prompts. New, separate templates serve
[Codex → Claude Code](switching-codex-claude.html) and
[Claude Code → Codex](switching-claude-codex.html). They reuse the Reading Queue
application and its dedicated `switching-start` teaching snapshot; no new hosted
application or dependency is required.

The [example record](../docs/switching-agents-examples.md) owns teaching scope;
the [cross-client record](../evals/handoff/2026-11-07-cross-client/README.md) owns
actual native outcomes and limits. Static/build/browser checks are separate from
those native sessions. The public build never copies the evidence tree.

The old route builds a canonicalized script/meta-refresh/link fallback. Its
script preserves query and fragment. A true HTTP 301 requires the separately
managed Cloudflare Single Redirect: the build emits no `_redirects` file, which
the former GitHub Pages host did not interpret either. The edge rule stays in
place with the Workers Static Assets host. The requested edge rule matches only `/reading-queue` and
`/reading-queue/` on the canonical host, targets the new URL with status 301 and
preserves the query string; the browser retains a fragment when Location supplies
none. Apply it only after the new destination is live. The latest deployment
record owns whether that rule is actually applied and verified.

## Runnable Reading Queue example

The [Reading Queue template](reading-queue.html) is the canonical website
walkthrough for the [separate runnable example](../docs/reading-queue-example.md).
It includes nine copyable prompts with expected results and checks. Adoption
names the skill; later prompts are ordinary work requests. The guide links to
the actual starter/completed Git snapshots, app source and demo, distinguishes
application checks from agent evidence, and keeps cloud deployment optional for
learners. Workers and D1 belong to that app, not to Context Docs.

The public build serves the walkthrough at `/examples/reading-queue/` and lists
that canonical URL in the sitemap. The old `/reading-queue/` URL returns HTTP 301
on the public site; its static fallback remains in the artifact and outside the
sitemap. The build reads only the authored public template for this page, never
the example workspace, private operator notes, project context or native-run logs.
Both existing entry pages link to the moved walkthrough. The owner authorized
its original publication after validation; the walkthrough is now
[live](https://context-docs.com/examples/reading-queue/) from the
[latest verified deployment](#latest-deployment).

## Targeted cleanup preview

The October 25 working-tree cleanup follows the
[comparison and UI/UX review follow-up](../docs/context-management-comparison.md#review-follow-up-preview).
It keeps the existing visual system, fixes guide navigation and mobile heading
spacing, clarifies comparison overlap/operating limits, and makes detailed
release qualifications optional during first use. Synthetic inputs, historical
evidence, installation commands and skill versions stay authoritative in their
existing sources. The owner subsequently authorized deployment from `c2414d4`;
the cleanup is now live. The preview checks below retain their original scope.

All 20 site tests and repository static checks pass. Desktop/mobile Chromium
checks cover the three pages, keyboard disclosure/fragment access, separate guide
links, copy feedback and no-JavaScript installation. No page-wide overflow or
JavaScript errors were observed at 1440×1000 and 390×844. These are local
mechanical/rendering checks, not an accessibility certification or user study.
Detailed review originals, disposition and before/after evidence are retained in
private notes under evidence ID `website-review-2026-10-25`. The later deployment
is recorded below; Cursor support and native testing remain postponed.

## October 26 comparison and example preview

The [review follow-up](../docs/reading-queue-example.md#october-26-review-follow-up-preview)
selects a local preview of targeted content, navigation and tutorial clarifications.
The comparison links directly to the runnable example, and the guide preserves
ordinary prompts while clarifying audit checks, native-memory conditions, historical
case scope and optional deployment. Existing visual design and the mobile table
remain; broader restructuring awaits learner feedback.

All 22 site tests and repository static checks pass. Local Chromium checks pass
at 1440×1000 and 390×844 for the new routes, all nine prompt copy handlers
(clipboard stubbed), step anchors, no page-wide overflow and no observed JavaScript
errors. The walkthrough and direct example link remain accessible without
JavaScript. Only the comparison and walkthrough HTML build outputs changed.
Original reviews, before/after browser evidence and preview receipts belong in
private notes under evidence ID
`website-review-2026-10-26`. The owner subsequently authorized website-only
deployment from `ee9211e`,
completed and verified below. The preview record retains its original scope;
installed skills and the example app are unchanged.

## Local evidence consolidation preview

The owner requested consolidating refresh evidence and adding a no-change stop
rule after independent commit reviews identified repetitive recording/publication.
The guide now has a compact summary linking the separate, unchanged synthetic
study and retrospective maintainer record. Existing evidence fragment URLs still
resolve. The homepage no longer promotes the latest unchanged check. Navigation
and public-source checks replace tests that required observation counts, exact
qualifier text and separate bookkeeping sections.

This was prepared and validated locally before the owner authorized deployment
from `e8ace0c`, now verified below. Original study records, historical receipts,
private evidence and skill packages remain intact. The project
[refresh boundary](../docs/project-decisions.md#refresh-recording-and-publication-boundary)
owns the stop rule.

## Technical minimalist UI reboot

The owner requested a full website UI/UX and identity reboot, including the logo,
favicon and README visual, using a technical minimalist light theme. The redesign
uses a cohesive near-white/white, graphite and cobalt system across
all four routes: sharp typography, thin rules, light code panels, an abstract C mark and responsive navigation. The earlier approachable story, simpler
steps, earlier setup and optional detailed examples are retained.

The [brand assets](../assets/README.md) include editable original SVG sources and
a 1600×840 PNG export for the README/social image. The canonical mark and favicon
match byte-for-byte. The build serves only thirteen explicit public files. The banner/wordmark SVG
masters, project context, journals and private review material are not copied.
Copy-button clearance uses a class applied during enhancement and preserves the
no-JavaScript baseline. The site workflow includes the new canonical mark in
both pull-request and push path filters, so later logo changes receive build checks.

The initial reboot passed static checks and 25 site tests. Local Chrome checks cover four routes
at 1440×1000, 900×1000, 390×844 and 375×812: logo loading, light theme, no page-wide
overflow or observed JavaScript errors, installation/copy behavior, disclosures,
reduced motion and no-JavaScript setup. All nine Reading Queue prompt controls
also pass pointer/copy checks at desktop and mobile sizes, with a stubbed
clipboard. The SVG banner, wordmark and 16/32px icon renders were inspected.
These are local functional/visual checks, not full accessibility conformance,
cross-browser certification or measured comprehension/conversion gains.

A counterpart review of brand/build integration found no blocker. Minor diagram
path and label refinements were applied and checked locally afterward. Detailed
implementation/review receipts are retained privately under evidence ID
`ui-reboot-2026-11-07`. The earlier review originals and artifact provenance
remain preserved in their original records.

The owner authorized committing, pushing and deploying this UI reboot on
November 7, 2026. The redesign is now deployed from `92042e9`; the
[latest deployment](#latest-deployment) retains its source and verification.
Skills, package versions and canonical examples are unchanged.

## Consistent SVG icons

The current brand uses an abstract C in the header, favicon, wordmark and
README illustration: a solid angular graphite shape with a detached cobalt terminal.
UI arrows, document
icons, disclosure controls and copy/success states use **Tabler outline 3.50.0**.
Eight original SVGs and their MIT license are [vendored locally](vendor/tabler/README.md).
The build embeds selected SVGs with `currentColor`, decorative accessibility
attributes and text labels; it ships `tabler-icons-LICENSE.txt` as the thirteenth
explicit artifact. Canonical code, prompts and Markdown diagrams retain their symbols.
There is no icon font, CDN, runtime library or package-install step.

The selection considered [Lucide](https://lucide.dev/),
[Heroicons](https://heroicons.com/), [Tabler](https://tabler.io/icons),
[Phosphor](https://github.com/phosphor-icons/core),
[Material Symbols](https://developers.google.com/fonts/docs/material_symbols) and
[Font Awesome](https://docs.fontawesome.com/web/). All offer SVG delivery.
Tabler's consistent 24px grid, outline strokes and broad catalog fit this site's
technical light theme; Phosphor's multiple weights and Material's variable axes
are not needed here. This is a project design choice, not a universal ranking.
The original package archive's SHA-512 integrity was checked before extracting
only the selected files. Updates require deliberately changing the pinned sources.

The refresh passes static checks and all 27 site tests. Local Chrome checks cover
all four routes at four viewport sizes, mobile navigation/keyboard interactions,
all nine walkthrough copy controls, and copy/disclosure icon states without an
icon runtime. A focused review caught a tablet arrow-direction mismatch; its fix
was confirmed by a focused source follow-up and browser assertions at
1440, 981, 980, 900, 800 and 390px. The arrow rules now share the card-stacking
media block. These checks do not establish cross-browser certification.

The icon refresh is part of the owner-authorized redesign deployment and does
not change the published skill release. Evidence ID:
`icon-refresh-2026-11-07`.

## Approachable homepage preview

This narrower preview is now incorporated into the broader
[technical minimalist UI reboot](#technical-minimalist-ui-reboot).

The owner requested a live/project currency check and fewer technical barriers,
especially on the homepage, with a lively attractive presentation. Fresh checks
on November 7 confirm that the existing live site matches committed source
`ede9d67` (deployed build `00c4b51`), apart from the retained edge analytics script.
This is presentation work, not a repair of missing release deployment.

The local preview puts a readable fictional handoff before short workflow steps
and earlier setup. Longer code examples stay available in native disclosures;
canonical prompts, examples, evidence links, old anchors and no-JavaScript setup
remain. The guide gets a direct setup action. The comparison adds a current-release
bridge while preserving its dated reviewed versions and research limits. Existing
visual identity and assets stay; there are no new dependencies or runtime services.

Static checks and all 24 site tests pass. Fresh local Chrome checks cover all four
routes at 1440×1000 and 390×844, entry-page controls, stubbed copy feedback,
no-JavaScript installation and reduced motion. A focused check confirms keyboard
Space toggling, automatic reveal of a previously closed demo through its source
fragment, and no page-wide overflow when expanded. New label contrast ratios
exceed 4.5:1; this is not a full accessibility audit. No measured comprehension
or conversion improvement is established. Two independent model reviews and one
focused counterpart review are retained privately under evidence ID
`website-review-2026-11-07`.

The initial preview was local and uncommitted; subsequent publication authorization
covers the broader redesign above. Skills, versions, frozen examples and
historical evidence are unchanged.

<a id="workers-static-assets-migration-prepared"></a>

## Local handoff and troubleshooting preview

The owner approved simplifying the November 12 working tree on `c0ee5ce`.
A short optional verification prompt now sits under Resume, using the project's
saved notes. Reading Queue remains the practice walkthrough; the standalone
synthetic exercise, its TOC entry and early README promotion are removed.
The former `first-handoff-check` fragment remains an alias at the shorter check.
The complete troubleshooting prompt is byte-identical to the earlier draft and
still collapsed by default. Its framing is shorter and suggests the ordinary
audit first when the skill is available. Both prompts are sourced from the guide
at build time. No skill or version changes are included. The owner authorized a
local commit after final review and subsequently requested push and website
deployment. That later publication is recorded below; release publication remains
withheld. The checks in this preparation section retain their local scope.

All 37 site tests and repository static checks pass. Canonical prompt parity and
unchanged troubleshooting text are checked independently. Compared with deployed
source `e1d5de5`, only `getting-started/index.html` changes in the generated output;
the public file allowlist is unchanged. Local Chrome checks pass at 1440×1000
and 390×844: the short check is inside Resume, the old fragment remains present,
troubleshooting starts collapsed, copy controls and selection fallback work, and
prompts remain available without JavaScript. Neither viewport has page overflow.
Clipboard writes were stubbed; the operating-system clipboard was not checked.
These are code/interface checks, not a new agent or human trial of the shortened
wording. User benefit remains unproven. Private evidence ID:
`simplify-handoff-2026-11-12`.

The earlier full-exercise preview rendered two synthetic handoff prompts plus
the diagnostic, with separate copy controls and a human checklist. Its canonical
Markdown was then unchanged. All 38 site tests, static checks and the same two
viewport/no-JavaScript checks passed; clipboard writes were stubbed. Only guide
HTML and CSS differed from the deployed build, with the allowlist unchanged.
That preview was not deployed. Private evidence ID:
`web-handoff-preview-2026-11-12`.

## Local experiments index and navigation preview

The owner requested a local preview of easier experiment discovery and one simpler
menu across the website, explicitly retaining Overview. The index and five-link
menu described above passed independent source review without findings. The owner
subsequently authorized local commits: `29afabd` contains the exact staged review
tree, explicitly accepted by the active review record before closure. These
commit-status records are separate and leave website output unchanged. At that
local-commit stage, nothing was pushed, deployed or released. The owner later
authorized pushing all three commits and deploying the index and navigation; the
[latest deployment](#latest-deployment) records that verified publication without
a new release.

All 46 site tests and repository static checks pass. Fresh local Chrome checks
cover all ten canonical pages at 1440, 768, 390 and 320px: menu labels, order,
relative targets, current-section markers and page width pass. Report/back links,
keyboard order, index dates and no-JavaScript content also pass, with no observed
browser exceptions. An initial 320px check found a long inline commit ID widening
the public-project report; scoped inline-code wrapping fixes it while tables keep
local scrolling. Both article bodies, canonical reports, evidence, skills,
workflow and release records are unchanged.

These are one-browser rendering and source checks, not cross-browser or
accessibility certification, new experiment results or measured human benefit.
That preview was served locally under an explicit lease; its source was later
published as recorded below. Operator evidence ID: `experiments-index-preview-2026-11-14`.

## Local experimental Cursor CLI preview

**Prepared locally, then published after separate owner authorization.** The
owner first requested experimental Cursor CLI support with clear test limitations,
kept local for review. Reviewed source `b9504c1` is now pushed and deployed;
the [latest deployment](#latest-deployment) owns verification. The original
preparation checks below retain their scope; no new release was selected.

The homepage and guide add an "Install in Cursor CLI (experimental)" panel. Its
copyable command comes from the README through the `CURSOR_INSTALL` marker. The
panel sits outside the Codex/Claude switch, so it stays visible with or without
JavaScript. A third switch button would overflow 320px layouts without style
changes, which are out of scope; `main.js` and `styles.css` are unchanged. The
guide also adds a Cursor adoption command and documented instruction-loading
note. The [trial record](../evals/cursor/2026-11-17-free/README.md) owns evidence
and limits.

All 48 site tests and repository static checks pass, including new tests for
canonical command parity, escaping, copy linkage and fail-closed behavior. A
shell control-flow test runs the install sequence with a fake `git` and a
synthetic destination: a failed clone copies nothing, even beside an existing
`context-docs` folder, and existing skill folders are preserved. Earlier local
headless Chrome checks of both pages at 1440, 768, 390 and 320px show no
page-wide overflow. The Cursor panel stayed visible when either client was
selected. These one-browser checks are not cross-browser or accessibility
certification.

## Cursor support label update

The owner authorized wording that says **experimental Cursor support, validated
through the CLI; editor not separately tested**, with commit, push and deployment,
and no new release. The patch preserves installation commands, prior anchors and
all native-trial qualifications. The reviewed patch is now deployed; the latest
deployment below records its source and checks.

## Latest deployment

### Freehand setup for v0.2.13

On December 25, 2026, [Landing page run 51728902734](https://github.com/jaredchu/context-docs/actions/runs/51728902734)
deployed [`18d05a5`](https://github.com/jaredchu/context-docs/commit/18d05a5d8fd11cbc2b97620200c8ad645861e0c5)
as Worker version `f0e0818c-49a7-49be-8b3c-2cc5cefb335e`. The
[live guide](https://context-docs.com/getting-started/) points Freehand users
to v0.2.13 and retains earlier setup versions for other clients.

Both CI manifests and the 21 artifact files matched the local build. Ten
canonical responses matched byte for byte and ten matched after removing the
injected analytics beacon and adjacent newline. The legacy Reading Queue
URL redirected to the worked example. These checks compare content, not
browser layout or agent behavior.

### Handoff evidence reuse note

On December 10, 2026, the [handoff evidence reuse note](https://context-docs.com/experiments/#handoff-evidence-reuse)
was deployed from [`98db642`](https://github.com/jaredchu/context-docs/commit/98db642503789cce439c2c830d49ed5adcc0f5a3)
as Worker version `db00f413-da8d-42e1-84da-df9a8a28aed5`.
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/48455395919)

All 52 site tests passed. Both CI manifests and all 21 uploaded files
matched the local build. All 20 canonical HTTPS resources matched, ten
exactly and ten after accounting for the injected Cloudflare analytics
beacon and its adjacent newline. The live note matched the approved copy.
The Reading Queue route still resolved to the canonical example.

### v0.2.12 single-skill installation

On December 8, 2026, [source `622bf23`](https://github.com/jaredchu/context-docs/commit/622bf237133bc846756d52134674de85c0f0b9ac)
made v0.2.12 the default for Codex and Claude Code in the Guide and walkthroughs.
The [Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/48037879903)
deployed Worker version `60674285-c396-4dcf-84c4-c9704ff9f649`.

All 52 site tests passed. Both CI manifests and the 21 uploaded files matched
the local build. All 20 canonical HTTPS resources returned 200. Ten matched
exactly and ten pages matched after removing the injected Cloudflare analytics
beacon. The legacy Reading Queue route returned 301 to the canonical example.
The live Codex and Claude Code commands select v0.2.12. The experimental Grok
Build and Antigravity commands select v0.2.11.

### Website audit fixes

On December 6, 2026, commit `da79160` made the Guide the install entry
point, moved the longer examples and release notes to their own pages, and
corrected the Reading Queue audit links. The deployment published Worker
version `37e8e5fc-b941-4ffc-b12a-c121a3fef6a0`.
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/47605726855)

All 53 site tests passed. The 21-file build and deploy manifests matched.
All 20 canonical HTTPS resources matched the build, and `/reading-queue/`
returned 301 to `/examples/reading-queue/`. Live Chrome checks covered the
Guide and walkthrough navigation at phone and desktop widths.

### Installer safeguards and upgrade guidance

On December 3, 2026, [source `3e1fbbe`](https://github.com/jaredchu/context-docs/commit/3e1fbbe69da5374971eb74cf43c75ce2ed42a9dc)
published the guarded Claude Code and Antigravity install commands and the
[clean upgrade steps](../docs/getting-started.md#upgrading). The
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46948689844) deployed Worker version
`431cfcd6-8400-4943-bdfb-ffd01f5de4b6`.

Static checks and all 52 site tests passed. Both CI manifests and all 21
uploaded files matched the pinned build. All 20 canonical HTTPS resources
returned 200. Ten matched exactly and ten HTML pages matched after accounting
for the existing Cloudflare analytics beacon and its line ending. The homepage
and setup guide both served the updated installer commands and the upgrade
guide link. The old Reading Queue URL returned 301 to the canonical example.

### Homepage comic and onboarding

On December 2, 2026, [source `d82f57b`](https://github.com/jaredchu/context-docs/commit/d82f57b6936b517bd9fe632ed3d4de37f241d8ad)
moved the notebook comic into the homepage hero and shortened the README and
homepage introductions. The homepage uses a square comic from 700px and the
original wide comic below that width. The
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46828384891)
deployed Worker version `a57dae2f-2086-42e5-8818-310c28544367`.

Static checks and all 52 site tests passed. Both CI manifests and all 21
uploaded files matched the pinned build. All 20 canonical HTTPS resources
returned 200. Ten matched exactly and ten HTML pages matched after accounting
for the existing Cloudflare analytics beacon and its line ending. The old
Reading Queue URL returned 301 to the canonical example. Chrome and WebKit
confirmed comic selection and the setup link at seven widths from 320px to
1440px.

### Experimental Cursor and Antigravity CLI handoff field note

On November 30, 2026, [source `1524aea`](https://github.com/jaredchu/context-docs/commit/1524aea0f837d096176cc812740e606e87e99a38)
added the field note to [Experiments](https://context-docs.com/experiments/#cli-handoffs).
The [Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46401668046)
deployed Worker version `8fea9a47-7e6a-4bc6-b18e-e644368a71e3`.
Static checks and all 52 site tests passed. Both CI manifests and all 19
uploaded files matched the pinned build. Eight live resources matched
exactly and ten HTML pages matched after removing the existing Cloudflare
analytics beacon. All 18 canonical responses returned HTTP 200, and the
old Reading Queue route returned HTTP 301 to the canonical example.

### Direct four-skill workflow guide link

On November 28, 2026, [source `c32af94`](https://github.com/jaredchu/context-docs/commit/c32af94f0228a629165beb9738dc22bb3af20ae6)
changed the Examples link to open the [four-skill workflow guide](https://github.com/jaredchu/ai-workflow-chatbot/blob/main/docs/workflow-guide.md)
directly. The [Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46134823541)
deployed Worker version `caecc86d-5a96-438c-962c-adc6c57fa833`. Static checks
and 52 site tests passed. The live Examples link and the guide’s two-index
buying example were verified. [Open the Examples entry](https://context-docs.com/examples/#chatbot-workflow-title)

### Project notebook comic

On November 28, 2026, source `b16a372` replaced the workflow illustration with
a notebook comic and updated the homepage to lead with keeping context in
project Markdown. The deployment used Worker version
`0ea55eea-6fd1-438c-813d-388fb82f600e`. [Source](https://github.com/jaredchu/context-docs/commit/b16a37274c1a82412ce0fce1e29c2872b89e9b84) · [Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46123994310)

Both CI manifests and all 19 uploaded files matched the pinned build. All 18
canonical HTTPS resources, including the homepage and comic, returned HTTP 200
with matching bytes. The old Reading Queue path returned HTTP 301 to the
canonical example. [Static checks](https://github.com/jaredchu/context-docs/actions/runs/46123994396)

### Four-skill chatbot guide link

On November 28, 2026, [source `08d07f0`](https://github.com/jaredchu/context-docs/commit/08d07f03c32727181579de2edbd39592691db479)
added the [four-skill chatbot guide link](https://context-docs.com/examples/#chatbot-workflow-title)
to Examples. The [Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46057146396)
deployed Worker version `eda73114-ef02-41fc-89fc-21c274786195`. The live
Examples page matched the locally built HTML and carried the verified guide
link. This was a website update.

### v0.2.10 install pin deployment

The v0.2.10 install pins went live from **`b949397`**
([exact source](https://github.com/jaredchu/context-docs/commit/b949397205d8b6435c5fc4e69078d49ebc2c854c)).
[Static checks](https://github.com/jaredchu/context-docs/actions/runs/46004255343) and the automatic
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/46004255345) passed.
The [Cloudflare deploy job](https://github.com/jaredchu/context-docs/actions/runs/46004255345/job/140523489103)
recorded Worker version `8912a6e5-023a-4385-bf17-510d092c048e`.

On November 27, 2026, both CI manifests and all 19 uploaded files matched a
rebuild from that commit. The empty `.nojekyll` marker is local to the build.
All 18 canonical HTTPS resources returned HTTP 200 and matched the artifact
byte for byte. The homepage and guide showed the released bundle and all four
v0.2.10 install examples. The old Reading Queue route returned HTTP 301 to
the example.

### v0.2.9 install pin deployment

The v0.2.9 install pins went live from **`9008ac6`**
([exact source](https://github.com/jaredchu/context-docs/commit/9008ac6a9def7e02bcc51c5f13254ead5aa2c6ef)).
[Static checks](https://github.com/jaredchu/context-docs/actions/runs/45556787801) and the automatic
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/45556787785) passed.
The [Cloudflare deploy job](https://github.com/jaredchu/context-docs/actions/runs/45556787785/job/139010838746)
recorded Worker version `0bee64a4-c724-47a9-838e-ace98d3f79c1`.

On November 25, 2026, both CI manifests and all 19 uploaded
`site-dist` files matched a rebuild from that commit. The empty `.nojekyll`
marker is local to the build. All 18 canonical HTTPS resources
returned HTTP 200 and matched the artifact byte for byte. The homepage
and guide showed the released bundle and all four v0.2.9 install commands. The
old Reading Queue route redirected to the example with HTTP 301. These checks
cover the canonical responses at verification time.

### Earlier JSONL retirement deployment

The [Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/45553915014)
deployed `45557cf` after the JSONL retirement. GitHub reported a successful
production deployment. The website retained the v0.2.8 install pins at that point.

### Earlier Markdown ticket deployment

Source **`a441129`** was deployed automatically by the
[Landing page workflow](https://github.com/jaredchu/context-docs/actions/runs/45480049082).
[Static checks](https://github.com/jaredchu/context-docs/actions/runs/45480049119),
site tests, the build and the [Cloudflare deploy job](https://github.com/jaredchu/context-docs/actions/runs/45480049082/job/138750627640)
passed. The deploy log records Worker version `50c5df17-a4c3-4a11-a92e-ff9c74d7e794`.

On November 25, 2026, both CI manifests and all 19 uploaded `site-dist` files
matched a rebuild from `a441129`. The empty `.nojekyll` marker is local to the
build. All 18 canonical HTTPS resources returned HTTP 200 and matched the
artifact byte for byte, including ten pages, sitemap, robots and six assets.
This check covers the canonical HTTPS responses at that time. The previous
deployment receipts retain their own redirect, browser and analytics results.

### Earlier Antigravity label deployment

**Experimental Antigravity support, validated through CLI; App and IDE not
separately tested** is live from **`4093383`**, by
[Landing page run 44032723332](https://github.com/jaredchu/context-docs/actions/runs/44032723332).
Fresh independent source review passed without findings; all sixteen selected
file hashes and the committed tree match the frozen review. Installation commands,
old anchors, immutable trial reports and all completion/loading/permission and
final-answer limits are retained. This is a support-label clarification with no
new compatibility trial, package change or release.

[Source CI](https://github.com/jaredchu/context-docs/actions/runs/44032723157),
all 51 site tests, build and actual Worker deployment pass. Both printed manifests
and all nineteen uploaded files match the pinned twenty-file build; upload omits
the empty `.nojekyll` marker. Eighteen canonical live resources match: eight
exactly and ten HTML pages after removing only the retained Cloudflare analytics
beacon. Ten canonical routes, sitemap, robots, eight redirects and the missing-route
404 pass. The comparison page retains its existing absence of `og:url`; its
canonical link is correct. Worker version: `fbe696e2-c81c-41e3-b9a2-fbb2ae9c9eca`.

Live headless Chrome checks pass on the homepage, guide and comparison at 1440,
768, 390 and 320px. The experimental label and App/IDE test limit are visible;
there is no page-wide overflow or observed browser exception. Canonical commands,
keyboard access, page-local stubbed copy feedback and no-JavaScript instructions
pass. The verification browser is stopped and the operating-system clipboard was
untouched. These are one-browser observations, not cross-browser/accessibility
certification, native trials or human-benefit evidence. No tag or release changed;
v0.2.7 remains the latest bundle. Operator evidence ID:
`antigravity-label-publish-2026-11-17`.

Later record-only commits do not supersede deployed source `4093383` or request
another deployment when their public build is identical.

### Earlier provisional Antigravity deployment

**Provisional Antigravity setup guidance** is live from **`712c31f`**, by
[Landing page run 44028002869](https://github.com/jaredchu/context-docs/actions/runs/44028002869).
The owner authorized committing and pushing the reviewed support changes and
deploying the website, with no new release. All 93 selected source hashes and the
committed tree match the completed independent source review. The original,
scoped and longer-timeout CLI records retain their as-run findings and limits;
their publication adds no new agent evaluation. App and IDE remain untested.

[Source CI](https://github.com/jaredchu/context-docs/actions/runs/44028002930),
all 51 site tests, build and actual Worker deployment pass. Both printed workflow
manifests and all nineteen uploaded files match the pinned twenty-file build;
upload omits the empty `.nojekyll` marker. Eighteen canonical live resources
match: eight exactly and ten HTML pages after removing only the retained
Cloudflare analytics beacon. Ten canonical routes, sitemap, robots, eight
redirects and the missing-route 404 pass. The comparison page retains its existing
absence of `og:url`; its canonical link is correct. Worker version:
`3f851a38-13bd-4d4d-aa1b-434e9d138c51`.

Live headless Chrome checks pass on the homepage, guide and comparison at 1440,
768, 390 and 320px. Provisional wording and the App/IDE test limit are visible;
there is no page-wide overflow or observed browser exception. Canonical commands,
keyboard access, page-local stubbed copy feedback and no-JavaScript instructions
pass. The verification browser is stopped and the operating-system clipboard was
untouched. These are one-browser observations, not cross-browser or accessibility
certification, native agent trials or human-benefit evidence. Skill packages and
versions are unchanged; no release or tag was created. The latest bundle remains
v0.2.7. Operator evidence ID: `antigravity-publish-2026-11-17`.

Later record-only commits do not supersede deployed source `712c31f` or request
another deployment when their public build is identical.

### Earlier Cursor support label deployment

**Experimental Cursor support, validated through the CLI; editor not separately
tested** is live from **`2efde55`**, by
[Landing page run 44011269553](https://github.com/jaredchu/context-docs/actions/runs/44011269553).
The owner authorized commit, push and deployment, with no new release. Fresh
independent source review passed without findings; the committed tree and all
sixteen selected file hashes match the frozen review. Original CLI trial evidence,
installation commands/guards, skills and versions are unchanged.

[Source CI](https://github.com/jaredchu/context-docs/actions/runs/44011269506),
all 48 site tests, build and actual Worker deployment pass. Both workflow manifests
and all nineteen uploaded files match the pinned twenty-file build; upload omits
the empty `.nojekyll` marker. Eighteen canonical live resources match: eight exactly,
ten HTML pages after removing only the retained Cloudflare analytics beacon.
Ten canonical routes, sitemap, robots, eight redirects and a missing-route 404 pass.
The comparison page retains its existing absence of `og:url`; its canonical link
is correct. Worker version: `5b939bb0-c04a-4b72-ba3d-a879307775c2`.

Live headless Chrome checks pass on the homepage, guide and comparison at 1440,
768, 390 and 320px. All show the broader Cursor label and the editor test limit,
with no page-wide overflow or observed browser exceptions. Installation commands,
keyboard access, page-local stubbed copy feedback and no-JavaScript instructions
pass. The temporary verification browser is stopped; the operating-system clipboard
was untouched. These one-browser observations are not cross-browser or accessibility
certification, an editor/agent trial or human-benefit evidence. No release or tag
changed; v0.2.7 remains the latest bundle. Operator evidence ID:
`cursor-label-publish-2026-11-17`.

Later record-only commits do not supersede deployed source `2efde55` or request
another deployment when their public build is identical.

### Earlier Cursor CLI deployment

Experimental [Cursor CLI support](https://context-docs.com/getting-started/#install-cursor)
is deployed from **`b9504c1`** by
[Landing page run 44008008982](https://github.com/jaredchu/context-docs/actions/runs/44008008982).
The owner explicitly authorized committing and pushing the reviewed changes,
then deploying the website, with no new release. The committed source matches
the final frozen review; independent source review passed after the fail-fast
installation repair. The original native trial and its limitations are unchanged.

[Source CI](https://github.com/jaredchu/context-docs/actions/runs/44008007421),
build and actual Worker deployment pass, including all 48 site tests. Both
workflow manifests and all nineteen uploaded files match the pinned twenty-file
build; upload omits the empty `.nojekyll` marker. Eighteen canonical live
resources match: eight exactly and ten HTML pages after removing only the
retained Cloudflare analytics beacon. All ten canonical routes and metadata,
sitemap, robots, eight redirects and a missing-route 404 check pass. The comparison
page retains its existing lack of `og:url`; its canonical link is correct.
Worker version: `e627ff91-669b-4e69-9dfe-42965fe0c77f`.

Live headless Chrome checks pass on the three changed routes (homepage, guide
and comparison) at 1440, 768, 390 and 320px, with no page-wide overflow or observed
browser exceptions. Cursor commands match the reviewed canonical block; keyboard
access, page-local stubbed copy feedback and no-JavaScript instructions pass.
The operating-system clipboard was untouched. These one-browser checks are not
cross-browser or accessibility certification, a new agent trial or human-benefit
evidence. Skills, versions, release records, tags and original studies are
unchanged; v0.2.7 remains the latest bundle. Operator evidence ID:
`cursor-cli-publish-2026-11-17`.

Later record-only commits do not supersede deployed source `b9504c1` or request
another deployment when their public build is identical.

### Earlier experiments-index deployment

The [experiments index](https://context-docs.com/experiments/) and shared five-link
main navigation are deployed from **`645b5a0`** by
[Landing page run 43608647622](https://github.com/jaredchu/context-docs/actions/runs/43608647622).
The owner authorized pushing all three local commits and deploying the reviewed
website, without a new release. All three reached their existing remotes.
Reviewed implementation `29afabd` has an exact accepted source-review binding;
`645b5a0` adds only factual records and produces the same twenty-file build.

[Source CI](https://github.com/jaredchu/context-docs/actions/runs/43608647711),
the build and actual Worker deployment pass, including all 46 site tests.
Both workflow manifests and all nineteen uploaded files match the pinned build;
the empty `.nojekyll` marker is omitted. Eighteen canonical live resources match:
eight exactly and ten HTML pages after removing only the retained Cloudflare
analytics beacon. All ten canonical routes and metadata, sitemap, robots,
eight redirects and the missing-route 404 check pass. The existing comparison
page still has no `og:url`. Worker version:
`4465abbb-65f0-49e1-8b7c-ad932ef83849`.

Live Chrome checks pass on every canonical page at 1440, 768, 390 and 320px,
including consistent menu labels/targets, current markers and contained page
width. Index dates, report/back links, keyboard order and no-JavaScript content
pass, with no observed browser exceptions. These are one-browser checks, not
cross-browser or accessibility certification or new human-benefit evidence.
Report articles, scientific scores, disputes, evidence, skills, release records
and tags are unchanged; v0.2.7 remains current. No new experiment or release.
Operator evidence ID: `experiments-index-deploy-2026-11-14`.

The deployed source remains `645b5a0` when later record-only commits advance
`main`; those records leave output unchanged and do not request another deployment.

### Earlier public-project experiment deployment

The reviewed [public-project documentation experiment](https://context-docs.com/experiments/public-project-docs/)
is deployed from **`2fcc0e9`** by
[Landing page run 43583879995](https://github.com/jaredchu/context-docs/actions/runs/43583879995).
The owner authorized pushing both reviewed commits to their existing remotes and
publishing the write-up on the website. Report `d99f9b6` reached the public remote;
the related private commit reached its existing private remote. No new release
was published; v0.2.7 remains current.

[Source static CI](https://github.com/jaredchu/context-docs/actions/runs/43583879948),
the build and actual Worker deployment pass, including all 43 site tests.
Independent Astra source review passed without findings. Its review record was
explicitly bound to the exact source commit while active, then closed after the
deployment checks and before these record-only updates.
Both printed workflow manifests and all eighteen uploaded files match the pinned
reviewed build; the empty `.nojekyll` marker is omitted. Seventeen canonical live
resources match: eight exactly and nine HTML pages after removing only the retained
Cloudflare analytics beacon. Six redirect checks and the missing-route 404 check
pass. All nine canonical routes, metadata, sitemap, robots and homepage discovery
checks pass; the unchanged comparison page has no `og:url`. The Worker version is
`e2e5fbd6-a777-45f6-8bb9-d2e8d0034e1c`.

Local and live Chrome headless checks at 1440×1000 and 390×844 confirm the full
report, nine score rows, nine audit rows, visible disputes and qualifications,
contained mobile table scrolling, no-JavaScript content and no observed exceptions.
These are one-browser rendering and HTTP/artifact checks, not a new agent or human
trial, cross-browser certification, accessibility certification or measured benefit.
Scientific wording, case evidence, scores, disputes, original study, skills,
release records and tags are unchanged apart from publication-status passages.
Operator evidence ID: `public-cases-publish-2026-11-14`.

The deployed source remains `2fcc0e9` when later record-only commits advance `main`.
These records do not change public output or request another deployment.

### Earlier November 13 experiment deployment

The reviewed [experiment write-up](https://context-docs.com/experiments/markdown-maintenance/)
is deployed from **`f89e638`** by
[Landing page run 43469707980](https://github.com/jaredchu/context-docs/actions/runs/43469707980).
The owner authorized pushing the reviewed product/private commits and publishing
the report on the website. Report `d3422f8` reached the existing product remote. No new release was published; v0.2.7 remains current.

[Source static CI](https://github.com/jaredchu/context-docs/actions/runs/43469708040),
the build and actual Worker deployment pass, including all 40 site tests.
Independent Astra source review passed with no findings. Both printed manifests
and all seventeen uploaded files match the pinned reviewed build; the empty
`.nojekyll` marker is omitted. Sixteen canonical live resources match: eight
exactly and eight HTML pages after removing only the retained Cloudflare analytics
beacon. Six redirect checks and the missing-route 404 check pass. Canonical
metadata, sitemap and homepage discovery checks pass; the unchanged comparison
page has no `og:url` metadata. The Worker version is
`848593c3-08ff-49ad-b6dc-5c63cba5d8b2`.

Installed Chrome headless checks at 1440×1000 and 390×844 confirm readable live
content, all six result rows, contained mobile table scrolling and no observed
JavaScript exceptions. These are one-browser rendering and HTTP/artifact checks,
not a new agent or human trial, cross-browser certification or measured benefit.
Scores, exclusions, adoption qualifications and study limits remain explicit;
original evidence, release records and tags are unchanged. Operator evidence ID:
`experiment-publish-2026-11-13`.

The deployed source remains `f89e638` when later record-only commits advance
`main`. These records do not change public output or request another deployment.

### Earlier simplified-guide deployment

The simplified guide is deployed from **`397873b`**, published November 12, 2026 by
[Landing page run 43144303153](https://github.com/jaredchu/context-docs/actions/runs/43144303153).
The owner requested pushing both reviewed commits to their existing remotes and
deploying the website, while withholding a release. Both build/deploy jobs and
[source static CI](https://github.com/jaredchu/context-docs/actions/runs/43144303105)
pass, including 37 site tests and the pinned Worker dry run.

The workflow's build and downloaded manifests agree. All sixteen uploaded files
match the pinned source build. The actual Worker deployment step succeeded with
version `3c3ba55a-fc49-43bf-8d23-0f4cd4df8013`. Fifteen canonical resources match:
eight exactly, seven HTML pages after removing only the existing approved
Cloudflare analytics beacon. The five redirect checks and missing-route 404 check
pass. These are HTTP/artifact checks, with the prior local desktop/mobile evidence
retained; they are not a new live browser, human or agent trial. Release records
and remote tags are unchanged. Private evidence ID:
`simplified-docs-deploy-2026-11-12`.

The deployed source remains `397873b` when later record-only commits advance
`main`. These records do not change public output or request another deployment.

### Earlier reviewed-documentation deployment

The reviewed documentation branch was merged into `main`, and the site was deployed
from **`e1d5de5`** on November 12, 2026 by
[Landing page run 43070183955](https://github.com/jaredchu/context-docs/actions/runs/43070183955).
The owner explicitly requested the merge and website deployment while withholding
a release. [Source static CI](https://github.com/jaredchu/context-docs/actions/runs/43070184257),
the build and actual Worker deployment pass. The 34 local site tests and repository
static checks pass; both printed workflow manifests and all sixteen uploaded
files match the pinned build.

All sixteen public file paths/hashes are identical to the prior audience
introduction deployment. The first handoff check and troubleshooting prompt are
available in the repository's Markdown guide; that deployed builder imports selected
snippets and does not render those new sections. This deployment adds no template
or visible website change. Fifteen canonical resources match (eight exactly,
seven HTML pages after removing only the existing Cloudflare analytics beacon).
Five redirect checks, resolving a relative Location against its request URL, and
the missing-route 404 check pass. These are HTTP/artifact checks, not a new browser
layout audit or native/newcomer trial. Release/tag state and skill versions are
unchanged. Private evidence ID: `reviewed-docs-deployment-2026-11-12`.

### Earlier audience introduction deployment

The audience introduction is live from **`d1ec2e6`**, published November 11, 2026 by
[Landing page run 43004281529](https://github.com/jaredchu/context-docs/actions/runs/43004281529).
The owner approved the local preview and requested commit and deployment. The
README and homepage invite people building through AI prompts while retaining
the broader positioning, existing planning files and experimental limits.
Skill behavior, versions and installed packages are unchanged.

All 34 site tests, repository static checks and source CI pass, including the
build and actual Worker deployment steps. Both workflow manifests and all sixteen
uploaded file paths/hashes match the pinned build. Fifteen canonical live
resources match: eight exactly and seven HTML pages after removing only the
existing Cloudflare analytics beacon. The five redirect checks and missing-route
404 check pass. These are HTTP/artifact checks; the prior local desktop preview
check is retained, with no new live layout audit, learner study or agent evaluation.
Private evidence ID: `context-docs-vibe-intro-publication-2026-11-11`.

### Earlier Workers migration deployment

The site runs on **Cloudflare Workers Static Assets** from **`ef102cd`**, deployed
November 9, 2026 by [Landing page run 42638202690, attempt 2](https://github.com/jaredchu/context-docs/actions/runs/42638202690/attempts/2).
The owner requested this migration and automatic deployment from `main`. The
asset-only Worker `context-docs-site` serves both custom domains; `workers.dev`
and preview URLs are disabled. The old GitHub Pages custom-domain binding is
removed. See [Deployment](#deployment) for automatic publishing and manual reruns.

Repository CI and the deployment build/deploy jobs pass. All sixteen uploaded
files match the pinned build by SHA-256; the empty `.nojekyll` marker is omitted.
All fifteen canonical live resources match: eight exactly and seven HTML pages
after removing only the retained Cloudflare analytics beacon. Missing URLs return
404. The `www` host and both old Reading Queue paths return HTTP 301 with query
strings preserved; HTTP redirects to HTTPS, and slash-less canonical routes return
HTTP 307 to their trailing-slash URL. These are HTTP/artifact checks, not a new
browser-layout audit, search-crawler validation or agent study.

The first automatic attempt uploaded the Worker but could not bind the domains:
Cloudflare rejected the existing externally managed GitHub Pages DNS records.
After removing only those eight apex A/AAAA records and the `www` CNAME, both
Worker custom domains were bound and the failed job was rerun successfully.
The verification TXT, existing Reading Queue rule, Full SSL, Always Use HTTPS and
analytics configuration were retained; a separate canonical `www` edge redirect
was added. Private evidence ID: `context-docs-workers-migration-2026-11-09`.

### Earlier creator attribution deployment

The creator attribution correction is live from **`c8bc929`**, published
November 9, 2026 by [Pages run 42559064156](https://github.com/jaredchu/context-docs/actions/runs/42559064156).
All seven canonical page footers link Jared Chu to his canonical CV at
<https://cv.jaredchu.com/>, matching his other project websites. Project-source
links, contribution credits, public copy and installable packages are unchanged.

All 34 site tests and static repository checks pass; both source CI workflows
and the manual build/deploy jobs succeeded. The sixteen uploaded files match the
pinned seventeen-file build (empty `.nojekyll` omitted). All fifteen canonical
live resources match exactly, and the legacy Reading Queue 301 preserves its
query. This verifies the URL correction and served files, not a new agent study
or browser-layout audit. Private evidence ID: `context-docs-creator-link-2026-11-09`.

### Earlier examples collection deployment

The examples collection is live from **`e38fede`**, published November 7, 2026 by
[Pages run 42375161164](https://github.com/jaredchu/context-docs/actions/runs/42375161164).
Both source CI workflows and the manual build/deploy jobs passed. The seven
canonical routes include the examples index, moved Reading Queue and two directed
switching walkthroughs; the old URL is a compatibility route.

All **sixteen uploaded files** match the pinned seventeen-file build by SHA-256
(the empty `.nojekyll` marker is omitted by upload). Eight non-HTML live resources
match exactly. Seven canonical HTML pages and the legacy fallback, checked before
the edge rule, match after removing only the previously approved Cloudflare
analytics beacon and inserted newline. The analytics configuration is retained.

Using the authenticated **cf CLI**, one Cloudflare Single Redirect was added after
the new destination was live. `/reading-queue/` and `/reading-queue` now return
**HTTP 301** to `/examples/reading-queue/`; query preservation passes three HTTP
checks, and Chrome verifies the original `#resume` fragment remains usable.
No DNS or unrelated Cloudflare setting was changed. The static compatibility page
remains in the artifact for direct-origin/fallback access.

Fresh local and live Chrome checks pass at 1440px and 390px across all seven
canonical routes, plus legacy-query/fragment and no-JavaScript index checks
(**sixteen checks per site run**). Branding/assets, canonical links, navigation,
no page-wide overflow and all copy controls are checked; clipboard writes were
stubbed. Static checks and **34 site tests** pass. The separate
[native case record](../evals/handoff/2026-11-07-cross-client/README.md) owns the two
implementation continuations and their qualifications; website checks do not add
agent outcomes or establish comparative benefit.

Reading Queue's `switching-start` tag is public at `ed3a02a`; its main documentation
is updated at `50ad018`. Original tutorial tags, live app deployment, skills and
installed packages are unchanged. Detailed private receipt/evidence ID:
`examples-implementation-2026-11-07`. A following record-only commit does not replace
the deployed SHA or require another deployment.

### Earlier website redesign deployment


On November 7, 2026, the owner authorized committing and deploying the full
website redesign and logo changes. The
[Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/42356590439)
built and deployed `main` at **`92042e9`**. Both source CI workflows and the
manual build/deploy jobs passed. The commit retains normal human authorship
and credits Codex and Claude for implementation, validation and review.

The technical light theme, simpler introduction/setup, abstract C identity,
consistent Tabler SVG icons and README artwork are live. All **twelve uploaded
files** match the pinned thirteen-file build by SHA-256; upload omits the empty
`.nojekyll` marker. Eight non-HTML live resources match exactly, including
`logo.svg`, `favicon.svg`, the README PNG and Tabler's MIT license. Each of four
HTML pages matches exactly after removing only the previously approved
Cloudflare analytics beacon and its inserted newline. The owner chose to keep
that edge injection; no Cloudflare setting was changed.

Fresh Chrome checks at 1440×1000 and 390×844 pass on all four routes: light theme,
loaded branding, canonical URLs, no page-wide overflow or observed JavaScript
errors. Homepage/guide checks also cover published v0.2.7 install pins, client
selection, stubbed copy feedback, native disclosures and no-JavaScript setup.
The repository passes static checks and 27 site tests. These are publication and
rendering checks, not OS clipboard validation, cross-browser certification or
new agent evaluations. Detailed receipt: private evidence ID
`website-redesign-deployment-2026-11-07`.

The deployment source stays `92042e9` when a later record-only commit advances
`main`. Final public artifact paths and hashes are unchanged by the record update,
so no second deployment is required.

### Earlier v0.2.7 release deployment


On November 7, 2026, the owner separately authorized website deployment for the
v0.2.7 release and required the site to be current with the repository. The
[Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/42348936504)
built and deployed `main` at `00c4b51`; both jobs passed. All ten uploaded public
files match the eleven-file repository build, which includes an empty `.nojekyll`
marker omitted by artifact upload. The live release labels and install commands
select core 0.2.7/adoption 0.1.16 at tag v0.2.7.

Six non-HTML resources match live bytes exactly. Each of four live HTML pages
adds exactly one Cloudflare Web Analytics beacon outside the repository; the
remaining HTML matches the build exactly. The owner chose to **keep it and record
the difference**, so no Cloudflare setting was changed. The repository adds no
analytics code, but live delivery includes this edge-injected script. This
qualification supersedes any blanket claim that the deployed site has no analytics.

Fresh Chrome checks pass on all four routes at 1440×1000 and 390×844: no page-wide
overflow or observed JavaScript errors, correct canonical URLs, released versions
and tag pins. Homepage/guide checks cover client selection, stubbed clipboard
feedback, evidence disclosure and installation with JavaScript disabled. These
checks do not validate the OS clipboard or agent behavior. The
[publication record](../docs/releases/v0.2.7-publication.json) owns hashes, exact
source and limits. Private evidence ID: `publish-v0.2.7-2026-11-07`.
Record/context commits do not replace this deployed SHA or require another
publication when the resulting public output is unchanged.

### Earlier deployment: October 26, 2026

On October 26, 2026, the owner-authorized [Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/40277604859)
built and deployed `main` at `e8ace0c`, publishing the evidence consolidation
and routine no-change stop guidance. Both jobs succeed; all 24 pinned site tests
pass. All ten uploaded and served public files match the pinned build by SHA-256;
the upload omits the empty `.nojekyll` marker as before. Canonical/Open Graph,
sitemap and robots metadata match. Only the homepage and getting-started output
changed from the previous deployment.

Fresh live Chrome checks at 1440×1000 and 390×844 pass for homepage navigation,
the compact qualified summary and separate source links, stop guidance, three
legacy fragment URLs, canonical prompt and stubbed copy feedback. No page-wide
overflow or JavaScript errors were observed; evidence and prompt remain accessible
without JavaScript. These are publication/rendering checks, not new refresh
outcome scoring or user-benefit evidence. Detailed receipt: private evidence ID
`website-deployment-2026-10-26-e8ace0c`. The requested task ends after the receipt and
context updates; no additional refresh or publication cycle is selected.

## October 26 paired-refresh evidence deployment

On October 26, 2026, the owner-authorized [Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/40270565743)
built and deployed `main` at `a0e636c`. The homepage links to the guide's
[latest paired no-change check](https://context-docs.com/getting-started/#paired-no-change-refresh-results).
Its 13/18 selected-file checks and 120 combined links remain separate from the
earlier 8/17-file, 69-link observations and the synthetic 19-file evaluation.
Visible limits retain the familiar same-chat setup, explicit no-change cue,
bounded selected sets, missing saved hash vectors/raw traces, ignored-state
exclusion and lack of ground truth/control/independent scoring. No general
idempotence or benefit is established. Private filenames/content remain unpublished;
skill packages and original refresh/study records are unchanged.

Both build and deploy jobs succeed, and all 24 pinned site tests pass.
All ten uploaded and served public files match the pinned build by SHA-256;
the upload omits the empty `.nojekyll` marker as before. Only the homepage and
getting-started HTML outputs change from `a97307e`. Four canonical URLs,
existing Open Graph URLs, sitemap URLs and the robots sitemap reference match.

Fresh live Chrome checks at 1440×1000 and 390×844 pass for both homepage evidence
links, all three sibling evidence sections and source links, visible scopes and
limits, private-scope exclusion, canonical refresh prompt and stubbed copy feedback.
No page-wide overflow or JavaScript errors were observed. The prompt and all
three evidence sections remain accessible without JavaScript; no host clipboard
write occurs. Opus 5.5, requested High, reviewed website presentation against the
written public records. One overstatement was corrected to say 120 links were
checked; final wording, tests and rendering were checked locally without another
reviewer run. This is separate from review of the original refresh outcomes or
retrospective entry, which was not performed.

Detailed evidence is retained privately under ID
`website-deployment-2026-10-26-a0e636c`. These are publication/rendering checks,
not a new refresh run, independent scoring or user study. Later record-only commits
retain this deployed SHA and need no further deployment when output is unchanged.

## October 26 earlier real-repository evidence deployment

On October 26, 2026, the owner-authorized [Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/40268041794)
built and deployed `main` at `a97307e`. The homepage links to the guide's separate
synthetic and real-repository refresh evidence sections. Visible real-use limits
retain the same-chat setup, explicit repeat cues, bounded checks, missing saved
manifests/traces, lack of ground truth/control and possibility of missed drift.
Private content and filenames stay unpublished. Skills and original study records
are unchanged.

Both workflow jobs succeed, and the pinned build passes all 24 site tests.
All ten uploaded and served public files match the pinned build by SHA-256;
the empty `.nojekyll` marker is omitted by upload as before. Only the homepage
and getting-started HTML outputs change from `6b1c9d6`. Four canonical URLs,
existing Open Graph URLs, sitemap URLs and the robots sitemap reference match.

Fresh live Chrome checks at 1440×1000 and 390×844 pass for the homepage evidence
link, distinct sections and their source links, visible limits, aggregate-only
private results, canonical refresh prompt and stubbed copy feedback. No page-wide
overflow or JavaScript errors were observed. The prompt, both evidence sections
and limits remain accessible without JavaScript; no host clipboard write occurs.
Opus 5.5, requested High, reviewed presentation against the public records;
suggested wording fixes were checked locally with no second reviewer run.

Detailed evidence is retained privately under ID
`website-deployment-2026-10-26-a97307e`. These are publication/rendering checks,
not new refresh subjects, independent scoring or a user study. Later record-only
commits retain this deployed SHA and need no additional deployment when output
is unchanged.

## October 26 refresh-guidance deployment

On October 26, 2026, the owner-authorized [Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/40262515843)
built and deployed `main` at `6b1c9d6`, publishing the canonical refresh prompt in
the beginner guide and a homepage link to that section. Existing skill versions
and the synthetic baseline's qualifications are preserved. The pinned source and
workflow pass all 23 site tests; both build and deploy jobs succeed. All ten
served public files match the pinned build and uploaded artifact by SHA-256;
the empty `.nojekyll` marker is omitted by upload as before. Only the homepage
and getting-started HTML outputs differ from the previous deployment.

Four canonical URLs, existing Open Graph URLs, sitemap URLs and the robots
sitemap reference match. Live Chrome checks at 1440×1000 and 390×844 pass for
the homepage-to-refresh link, fragment, canonical prompt, copy feedback, no
page-wide overflow and no observed JavaScript errors. The prompt is accessible
without JavaScript. Clipboard writes were stubbed in fresh contexts; no host
clipboard write occurred. An initial Python HTTP client received 403; successful
canonical byte checks used Node fetch, complemented by the Chrome checks.

Detailed evidence is retained privately under ID
`website-deployment-2026-10-26-6b1c9d6`. These are deployment/rendering checks,
not a new native evaluation or user study. Later record/context commits do not
replace this deployed SHA or require another deployment when output is unchanged.

## October 26 comparison and example deployment

On October 26, 2026, the owner-authorized [Pages workflow](https://github.com/jaredchu/context-docs/actions/runs/40258260595)
built and deployed `main` at `ee9211e`. The pinned source passed all 22 site tests;
both workflow build and deploy jobs succeeded. All ten served files match the
pinned build and uploaded artifact by SHA-256. The local eleven-file build's
empty `.nojekyll` marker is omitted by artifact upload as before.

Four canonical URLs, existing Open Graph URLs, sitemap URLs and the robots sitemap
reference match. Live Chrome checks pass at 1440×1000 and 390×844 for the new
comparison-to-example routes, all nine copy handlers, step anchors, no page-wide
overflow, no observed JavaScript errors and the no-JavaScript path. Clipboard
writes were stubbed inside fresh contexts; no host clipboard write. These are
publication/rendering checks, not a new native evaluation or user study.

The example was not redeployed: its only Actions run remains the October 25
`0f68893` deployment, and read-only health checks before/after still report that
full revision. The receipt is retained privately under evidence ID
`website-deployment-2026-10-26-ee9211e`. Later record/context commits do not replace
this deployed source or require another deployment when output is unchanged.

## Initial Reading Queue publication

On October 25, 2026, the [workflow](https://github.com/jaredchu/context-docs/actions/runs/40158912040)
built and deployed `main` at `b38853d`, publishing the runnable Reading Queue
walkthrough. All 22 site tests passed in the pinned source and workflow. All ten
served files match the pinned build and uploaded artifact by SHA-256; the local
eleven-file build includes an empty `.nojekyll` omitted from upload. Four HTML
canonical links, sitemap URLs and the robots sitemap reference match. Existing
Open Graph URLs, where present, match their canonical links.

Live Chrome checks pass at 1440×1000 and 390×844, including all nine prompt copy
buttons, step anchors, navigation from both entry pages, no page-wide horizontal
overflow and no uncaught JavaScript errors. These are application/rendering
checks, not accessibility certification or a user-benefit study. The
[separate app](../docs/reading-queue-example.md) and focused ordinary-prompt
observation have their own evidence and limits. The detailed receipt remains in
private notes under evidence ID `website-deployment-2026-10-25-b38853d`.

Later record/context commits do not replace this deployed source or require
another deployment if output and deployment behavior are unchanged.

## Previous cleanup deployment

On October 25, 2026, the [deployment workflow](https://github.com/jaredchu/context-docs/actions/runs/40155726392)
successfully built and deployed `main` at `c2414d4`, publishing the targeted
website cleanup. All 20 site tests passed in a clean pinned source snapshot and
the deployment workflow. All nine served public files matched both the pinned
local build and uploaded artifact by SHA-256 over canonical HTTPS responses.
All three HTML canonical links, sitemap URLs and the robots sitemap reference
matched. The ten-file local build includes an empty `.nojekyll` marker omitted
by the upload.

Every build file also matches the previously verified local cleanup preview.
This deployment verification covers response bytes and metadata; the earlier
local browser checks retain their original scope. No new live-browser rendering
or agent evaluation ran. The detailed receipt is retained in private operator
notes under evidence ID `website-deployment-2026-10-25-c2414d4`.
The previous `9b6ee38` deployment and its receipt remain historical evidence.
Later record/context commits do not supersede this deployed source or require
another deployment when website output and deployment behavior are unchanged.

## Search discovery

`SITE_URL` in [build.py](build.py) owns the canonical HTTPS origin. The build uses
it for the canonical link, Open Graph URLs, robots sitemap location and sitemap.
The sitemap lists only public HTML pages; it has no invented modification dates.
The crawler policy permits crawling the public artifact and introduces no
training-specific restrictions. Search access and model-training preferences are
separate; this policy is not a guarantee of indexing, citations or recommendations.

After deploying these files:

1. Check the live `robots.txt`, sitemap, canonical links and redirects. Cloudflare
   can modify robots responses or challenge requests separately from repository
   rules. Check the actual response and verified crawler traffic; a spoofed
   user-agent request alone does not prove a real crawler has access.
2. Verify the domain in [Google Search Console](https://search.google.com/search-console/about)
   and [Bing Webmaster Tools](https://www.bing.com/webmasters/about), then submit
   `https://context-docs.com/sitemap.xml`. These account registrations and
   submissions are not performed by the build or deployment workflow.
3. Inspect indexing and referral traffic before claiming discovery. Keep crawler
   access controls separate from any decision about training reuse.

See [OpenAI crawler guidance](https://developers.openai.com/api/docs/bots),
[Anthropic crawler guidance](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
and [Google's AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## Deployment

Live site: [Context Docs](https://context-docs.com/).

The site uses an **asset-only Cloudflare Worker** with Workers Static Assets
([latest deployment](#latest-deployment)). The root
[wrangler.jsonc](../wrangler.jsonc) names the Worker `context-docs-site` and
serves `.local/site-dist` with no Worker script. Its settings are:
`html_handling: auto-trailing-slash`, `not_found_handling: none`, custom-domain
routes for `context-docs.com` and `www.context-docs.com`, with `workers_dev`
and preview URLs disabled. Pre-cutover checks use a separate temporary configuration.

The [landing-page workflow](../.github/workflows/site.yml) works as follows:

- **Pull requests validate only.** The build job runs
  repository static checks (`evals/checks/static_checks.py`) and the site tests,
  then builds and prints a SHA-256 manifest. It runs `wrangler deploy --dry-run`
  without credentials and uploads `.local/site-dist` as the `site-dist` artifact.
- **Pushes to `main` deploy automatically** once the build job passes, if they
  touch a build input. Build inputs are the site templates, styles, script,
  favicon, build/test code and vendored icons; the selected root assets; the root
  README; the getting-started and demo sources; both examples; skill `VERSION`
  files; `wrangler.jsonc` and the workflow itself. This README and deployment
  records are excluded, so record-only commits do not start a build or deployment.
- **Manual reruns** use **Landing page** → *Run workflow* on `main` with
  **deploy** selected. On other refs, the deploy job is skipped.
- The deploy job downloads the same `site-dist` artifact, prints its manifest
  and runs `wrangler deploy`. It does not rebuild. Wrangler is pinned to
  **4.113.0** (via `npx`) on Node 24. Only this job receives the
  `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` repository secrets. It runs in
  the `production` environment, and the `context-docs-production` concurrency
  group serializes it. A freshness check skips superseded site output or deployment
  configuration; record-only commits that leave both unchanged do not prevent a
  pending deployment. Deployed versions are tagged with their source SHA.

Artifact upload excludes hidden files, so the empty `.nojekyll` marker is not
deployed, as it was not on GitHub Pages either. The Reading Queue 301, canonical
`www` redirect and Cloudflare Web Analytics are zone-level rules outside this
repository. The coordinator manages them, not Wrangler.

Because pushes to `main` now publish, authority to push a site-input change to
`main` is also authority to deploy it. Keep unreviewed site changes on branches
or pull requests.

### Deployment checklist

Apply the [refresh recording and publication boundary](../docs/project-decisions.md#refresh-recording-and-publication-boundary)
before this checklist. A routine unchanged refresh is not a reason to create
website content; publication still needs useful new information and task authority.

- [ ] Determine whether the change affects public website output or deployment
  behavior. Verification receipts, journals, project context and this README do
  not become website content. Some Markdown does: the root README, selected
  guide/demo sections and examples feed [build.py](build.py). Judge the actual
  inputs rather than treating every documentation change as deployable content.
- [ ] If only records or context changed, retain the existing deployed SHA and
  receipt and stop without deploying again. `main` may advance beyond the
  deployed commit. If output impact is uncertain, build locally and compare
  public file paths and per-file SHA-256 hashes with the last deployment's
  retained manifest, artifact or a build from its exact source SHA. Compare file
  contents rather than archive digests, and account for the documented omission
  of the empty `.nojekyll` marker. Identical output needs no routine redeployment;
  deployment-behavior changes or an explicit owner-requested rerun are separate
  reasons to deploy.
- [ ] When deployment is needed and authorized, record the exact selected `main`
  SHA, run the site tests and build, and check relevant CI. A push of build inputs
  to `main` deploys automatically. Otherwise, dispatch **Landing page** on `main`
  with **deploy** selected. Verify the run's source SHA and successful build/deploy
  jobs, and compare the two printed manifests.
- [ ] Compare the uploaded artifact and canonical live HTTPS responses with that
  pinned build, including public file paths/hashes and HTML/robots/sitemap
  metadata. Record failures and verification limits; byte checks do not establish
  browser rendering or agent behavior.
- [ ] Save one deployment receipt in the appropriate operator notes and update
  the concise public summary and context. Keep the SHA actually deployed and
  workflow identity; do not replace them with a later record-commit SHA. Commit
  and push those records when authorized, check their applicable CI, then stop.
  That follow-up commit does not start another deployment/receipt cycle unless
  it also changes website output or deployment behavior, or the owner requests
  another run. Preserve historical receipts.

This checklist grants no deployment, commit or push authority. Pushing build
inputs to `main` deploys them, so treat that push as publication. Recording evidence
does not create a pending deployment merely because `main` now has a newer SHA.
Path filters exclude record-only commits.

## Historical GitHub Pages configuration

<a id="github-pages"></a>
*Historical:* this describes hosting before the
[Workers Static Assets migration](#workers-static-assets-migration-prepared). The
DNS and Pages settings below describe the former origin. Earlier deployment
records above refer to this setup; the custom-domain binding has been removed.

Under that setup, deployment was manual: select **GitHub Actions** as the Pages source in
repository Settings → Pages, then run **Landing page** on `main` with **deploy**
selected. The GitHub Pages deploy job has been removed from the workflow.

The custom domain is `context-docs.com`. Cloudflare DNS points its four A and four
AAAA records to GitHub Pages, with `www` pointing to `jaredchu.github.io` by CNAME;
these records are proxied. Cloudflare provides the public certificate with
**Full** SSL mode and **Always Use HTTPS** enabled. Full encrypts the origin
connection without validating the origin certificate; visitor HTTPS does not
depend on GitHub issuing a certificate for this domain. GitHub Pages handles
hosting and the `www` redirect. Domain configuration lives in Pages settings; this Actions-based
deployment does not require a repository CNAME file. The page uses relative asset
links. Do not publish the repository root as the site artifact.

The migration replaced the former hosting records with Worker-managed DNS,
added the canonical `www` edge redirect, verified the retained settings and
removed the Pages custom-domain binding only after the Worker served the domain.
The [latest deployment](#latest-deployment) owns the cutover result and limits.

See [GitHub's custom-workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
and [custom-domain guidance](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site).
