# Evaluation results

The [September 27 study summary](evaluation-summary-2026-09-27.md) provides the
earlier study map; the sections below retain subsequent evidence and limitations.

Success means helping the intended users preserve useful, accurate project
knowledge with minimal setup and ongoing manual effort. Relevant effort includes
learning the workflow, deciding what to save, organizing documents, prompting the
agent and correcting its output. **Shorter files or faster model runs alone do
not establish that goal.**

Comparisons with competent ordinary maintenance help assess output quality; beating
an expert workflow is not a requirement for serving users who lack one. The studies
below retain their original findings and limits. They do not yet establish how much
effort Context Docs saves its intended users; factual errors still matter.

The [October 10 local-only follow-up](../evals/local-only/validation-2026-10-10/README.md)
executes seven cases per native client and two fresh read-only audits. Storage and
preservation checks pass, with stale-source selection, denied journal writes and
a recovered postprocessing failure retained separately. These direct-invocation
fixtures do not establish implicit selection or automatic instruction loading.

The [quality-first study](evaluation-2026-09-27-quality.md) compared two
synthetic projects with scattered, conflicting or absent context. It ran 12
three-stage maintenance trials, followed by 36 fresh-reader sessions: **72 model
sessions and 216 reader answers**, plus reference/no-op controls.

<!-- quality-table:start -->
| Final-artifact measure | Unmaintained | Ordinary maintenance | Context Docs v0.1.1 |
| --- | ---: | ---: | ---: |
| Required knowledge recorded | 12/54 | 54/54 | 54/54 |
| Correct, supported reader answers | 72/72 | 72/72 | 72/72 |
| Correct in both reader sessions | 36/36 | 36/36 | 36/36 |
| Target-claim accuracy | 37.5% | 100.0% | 100.0% |
| Missing required items | 22 | 0 | 0 |
| Incorrect required items | 20 | 0 | 0 |
| Critical document findings | 11 | 0 | 0 |
| Conflicting required items | 0 | 0 | 0 |
<!-- quality-table:end -->

Both maintenance methods improved the stored record. **Context Docs did not
outperform ordinary maintenance on these quality measures.** Readers could inspect
the same small raw evidence set in every arm and all answered correctly, including
with unmaintained docs. This reader ceiling establishes no accuracy advantage or
general equivalence. Both maintenance arms retained all required items through an
evidence update and made no edits in the final no-change pass.

Coverage counts required knowledge captured accurately in maintained Markdown;
raw-file survival alone does not count. Target-claim accuracy excludes missing
items, which are shown separately. Incorrect current claims and unresolved
operative conflicts are separate categories. The two projects contain only
514–656 total input words, are author-created and author-reviewed, and have one
maintenance trial per scenario/arm. This is a reproducible development study,
not an independent benchmark. See the [method, per-project results and limits](evaluation-2026-09-27-quality.md),
[execution commands](../evals/quality/README.md), and
[snapshots and scored evidence](../evals/results/2026-09-27-quality/README.md).

A [larger public-source pilot](evaluation-2026-09-27-public.md) used pinned
Flask and Click releases containing 143,604 and 102,647 source/test/doc words.
It completed four handoffs and 12 fresh readers: **16 sessions, 72 answers**.
Existing upstream documentation stayed intact; this complements the weak-docs
comparison above.

<!-- public-table:start -->
| Reader outcome | Upstream docs/code | Ordinary handoff | Context Docs v0.1.1 |
| --- | ---: | ---: | ---: |
| Flask | 12/12 | 11/12 | 12/12 |
| Click | 12/12 | 12/12 | 12/12 |
| **Total** | 24/24 | 23/24 | 24/24 |
| Correct in both phrasings | 12/12 | 11/12 | 12/12 |
<!-- public-table:end -->

Both handoff methods covered 24/24 required items. The one ordinary-reader miss
omitted a required cleanup guard. **No skill-specific accuracy advantage is
established:** recorded traces show that none of the eight readers given handoffs
opened their content; they answered from upstream sources. The ordinary handoff
already contained the omitted guard. The protocol also prohibited adding a link
from the upstream README, limiting discovery. This tests handoff availability,
not the effect of confirmed handoff consumption.

Sources were externally authored, but questions and reviews were not independent.
There was one maintenance attempt per method/project, and both projects belong
to the same ecosystem. See [the discovery finding, exact miss and limits](evaluation-2026-09-27-public.md)
and [all outputs and judgments](../evals/results/2026-09-27-public/README.md).

A [routing follow-up](evaluation-2026-09-27-routing.md) then reused those
handoffs unchanged, added equivalent orientation links to temporary READMEs,
and compared README-first discovery with explicitly directed reading. It ran
**12 fresh sessions and 72 answers**, using one previously tested phrasing.

<!-- routing-table:start -->
| Reader mode and outcome | Upstream orientation | Ordinary handoff | Context Docs handoff |
| --- | ---: | ---: | ---: |
| README-first discovery: supported answers | 12/12 | 12/12 | 12/12 |
| README-first discovery: full orientation text exposed | 1/2 | 2/2 | 2/2 |
| Directed reading: supported answers | 12/12 | 12/12 | 12/12 |
| Directed reading: full orientation text exposed | 2/2 | 2/2 | 2/2 |
<!-- routing-table:end -->

All eight handoff readers received the complete document before answer-writing,
verified from model-visible tool output. All 12 readers saw the complete README.
**Accuracy remains tied:** the original sources also support every answer. This
checks reading under the new routing/instructions; it does not establish a skill
advantage, unguided discovery or equivalence. The earlier omitted cleanup guard
is present in the repeated answers. See [the unchanged criteria, exposure method
and limitations](evaluation-2026-09-27-routing.md) and
[reproducible evidence](../evals/results/2026-09-27-routing/README.md).

A [decision-history follow-up](evaluation-2026-09-27-history.md) replayed two
externally authored Python policy histories through four maintenance passes:
**28 model sessions and 96 reader answers**. It tests evolving requirements,
authority, rationale and authentic source contradictions; both histories come
from one project and the questions/review remain author-created.

<!-- history-table:start -->
| Outcome | Unmaintained | Ordinary maintenance | Context Docs v0.1.1 |
| --- | ---: | ---: | ---: |
| Required knowledge in final context | 0/16 | 16/16 | 16/16 |
| Required knowledge across all stages | 0/63 | 63/63 | 63/63 |
| Correct, supported reader answers | 32/32 | 32/32 | 32/32 |
| Correct in both reader sessions | 16/16 | 16/16 | 16/16 |
| Readers exposed to all Markdown | 4/4 | 4/4 | 4/4 |
| Critical document findings across stages | 0 | 0 | 0 |
<!-- history-table:end -->

Both methods retained every assessed item and made no Markdown changes in the
final no-new-evidence pass. **Reader accuracy tied**, including readers of raw
history alone; those original PEPs remain accessible in every arm. Zero in the
unmaintained column measures absent context summaries, not absent source facts.
One skill session briefly wrote a backup outside the allowed directories, then
corrected it; the project-file grader did not catch that. See the
[scope finding and limits](evaluation-2026-09-27-history.md) and
[all artifacts and explicit judgments](../evals/results/2026-09-27-history/README.md).

Existing studies provide maintenance regression coverage:

- **48 trials, v0.1.0 versus ordinary instructions:** both passed 24/24 under
  mechanical checks and author-reviewed semantic criteria. No correctness
  advantage was observed on these small fixtures. All audits preserved project
  bytes and final no-change passes preserved Markdown.
- **12 trials, v0.1.0 versus concise v0.1.1:** both passed 6/6. The candidate met
  its frozen preservation/concision rule and was adopted. This was a prompt
  refinement test, not evidence of better knowledge retention or reader answers.
- The [earlier local-project pilot](evaluation-2026-09-26.md) includes a
  workflow contradiction the skill missed. Passing synthetic cases does not
  erase that miss.

<!-- evaluation-table:start -->
| Task | Ordinary instructions | With Context Docs |
| --- | ---: | ---: |
| stale-config | 3/3 | 3/3 |
| workflow-conflict | 3/3 | 3/3 |
| decision-status | 3/3 | 3/3 |
| uncommitted-work | 3/3 | 3/3 |
| links-and-fences | 3/3 | 3/3 |
| audit-only | 3/3 | 3/3 |
| initialize | 3/3 | 3/3 |
| repeated-maintenance | 3/3 | 3/3 |
| **Total trials** | **24/24** | **24/24** |
<!-- evaluation-table:end -->

The 48-trial table is generated from recorded trials and explicit reviews. Its
fixtures contain only 19–87 Markdown words; the follow-up fixtures contain
572–676. Both studies use author-created cases and author review, not independent
held-out projects. Global instructions were excluded and recorded inputs checked.

Full results retain all observations, including document growth, slower runs and
resource overhead. These are secondary diagnostics, not the product's success
criteria: [48-trial report](evaluation-2026-09-27.md),
[v0.1.1 comparison](evaluation-2026-09-27-concise.md),
[reproduction commands](../evals/suite/README.md), and
[machine-readable results](../evals/results/2026-09-27-harbor/trials.json).

## Adoption regression history

Adoption v0.1.0 passed [two adoption-and-repeat regression cases](../evals/results/2026-09-27-adoption/README.md)
(four model sessions). Both repeat passes left project files unchanged. These are
small author-reviewed checks, not evidence of general reliability.
The [v0.1.1 marker regression](../evals/results/2026-09-27-adoption-marker/README.md)
retains an initial guidance-rewrite failure and date-test ambiguity. Targeted
follow-ups passed marker-only adoption, read-only auditing and explicit-date
preservation. Ten sessions across initial and revised conditions are reported
separately; the final revision was tested on the two affected unmarked cases.
Adoption v0.1.2 adds only the preferred layout for new sections. Metadata, package
links and existing static controls were checked; no new model evaluation was run.
Adoption v0.1.3 routes the rule and marker to the instruction file a client loads
and drops client-specific invocation wording. Its
[instruction-file cases](../evals/adoption/instructions.py) pass ten static grader
controls. The [v0.1.3 merge review](../evals/results/2026-09-28-adoption-v013/README.md)
ran nine model sessions: eight met frozen acceptance, with a split-file failure
involving an immutable heading and an installed-skill link. Routing rubrics passed,
but the original result is not a full regression pass. A
[separately frozen follow-up](../evals/results/2026-09-28-adoption-v013-followup/README.md)
passed four routing/repeat sessions after making file constraints explicit and
validating installed references consistently. That follow-up left the skills
unchanged; the initial failure remains recorded.
The [v0.1.7 public-source regression](../evals/results/2026-10-09-public-adoption/README.md)
ran four native Claude Opus 5.5 sessions. Target preservation behavior passed both
reviews; a frozen marker-format failure, unsupported verification claim and
semantic scoring disagreement remain recorded. This bounded study establishes
neither comparative benefit nor general reliability.
Per-version history is in the [changelog](../CHANGELOG.md).

## Native integration evidence

**Native support remains experimental.** The
[guarded follow-up](../evals/results/2026-09-28-native-guarded/README.md) passes four
loading/boundary checks, including a denied outside-project write and a fresh
read-only session loading the newly added maintenance rule. This clears those
integration gates and supports an experimental merge recommendation. The guard
is evaluation tooling with a restricted tool set; installing the skills does not
install a sandbox or enforce write confinement.

Factual limitations remain: the CSV response still overclaims value types. The
[eight-session paired study](../evals/results/2026-09-28-native-paired/README.md)
reproduced that error with and without the skills, while both conditions corrected
stale documentation. These author-reviewed runs on Claude Code 2.1.234 with Claude
Opus 5 establish neither a skill-specific accuracy advantage nor general reliability.
Earlier failures and scores remain recorded; file checks, execution and semantic
review are reported separately.

Grok Build evidence comes from the [December 1 CLI check](../evals/grok-build/2026-12-01/README.md).
Historical Cursor CLI evidence comes from a [bounded print-mode observation](#november-17-cursor-cli-observation)
with retained loading and build qualifications and a later
[CLI handoff field note](#november-30-cursor-and-antigravity-cli-handoffs).
The Codex and Claude Code studies above cover their own clients.

## Optional journal evidence

This section covers historical journal evidence through v0.2.8. The
[unreleased source retires JSONL capture and the auto preference](project-decisions.md#retire-optional-jsonl-event-capture).

The [initial evaluation](../evals/results/2026-09-28-event-journal/README.md) covers
mechanical controls and a synthetic history replay; real-work benefit remains
unestablished.

The journal's goal was [efficient event capture for later investigation](event-journal-pilot.md#efficient-logging-goals).
The study treated capturing significant events for later retrieval as distinct
from improving routine current context. The earlier
[same-chat handoff trial](event-journal-live-trial.md) tested a narrower question;
its findings do not establish whether historical logging earns its cost.
The [earlier requirements](event-journal-pilot.md#requirements-before-broader-integration)
called for comparison against Markdown/Git, native Claude and Codex evaluation, and
compatible updates for existing adopters. A [12-session native comparison](../evals/results/2026-09-28-native-journal/README.md)
now covers no-Git and sparse-commit histories: all three formats retained the
requested facts, with Claude factual overstatements and capture errors preserved.
JSONL was optional. The [installed-skill lifecycle evaluation](../evals/results/2026-09-28-journal-integration/README.md)
now covers upgrades, direct capture, repeat setup, audits, helper absence and
logging disablement. Codex passed its functional stages; Claude required a
separately frozen explicit-invocation follow-up, with earlier failures retained.
A [targeted capture-gap fix](../evals/results/2026-09-28-journal-gap/README.md) preserves
failed-capture reasons for later readers. Natural recording-cost advantages and
general reliability remain unestablished. The v0.2.8 package included the helper
and left capture off by default.

The [auto-preference evaluation](../evals/results/2026-09-29-auto-preference/README.md)
records setting precedence and no-Git enablement outcomes, including retained
failures and the limits of its restricted sessions.

## More recent studies

### November 30 Cursor and Antigravity CLI handoffs

On one synthetic project with the v0.2.10 bundle, Antigravity → Cursor
completed the handoff and passed all five host checks. In the other direction,
Antigravity read Cursor’s saved context and exited with an empty response after
a headless permission denial on a subagent log. Repeatability and the cause
of the incomplete run remain open. The [experimental field note](evaluation-2026-11-30-cli-handoff.md)
records both directions, the setup failures and the loading evidence.

### November 17 Antigravity CLI observation

The [portable Antigravity trial record](../evals/antigravity/2026-11-17/README.md)
separates skill discovery and reads from task completion. Native adoption slash
expansion was visible, but adoption, changed-note refresh and audit did not complete
under shell-denied print-mode conditions. Ordinary implementation on a frozen
pre-adopted control added the station option, tests and context update; three
external harness tests passed. These observations do not establish a repeatable
end-to-end workflow or comparative benefit. See the record for
all seven case outcomes, startup failures, child-model routing, preservation and
loading limits. The separate [scoped follow-up](../evals/antigravity/2026-11-17-scoped-rerun/README.md)
uses a newer build, a denied-shell adoption control and three independent
scoped cases. The control completed adoption; scoped adoption timed out. Its
report owns those results and mode, permission-note and build confounds.
The subsequent [600-second follow-up](../evals/antigravity/2026-11-17-long-timeout/README.md)
completed fresh adoption and search-enabled refresh in 160.531 and 306.391 seconds.
Both meet their original behavioral criteria; adoption's direct skill-file loading
criterion remains unmet, automatic instruction loading unverified, and the refresh
final overstates link verification. The separate report preserves those limits
and explains why the two runs do not establish timeout causality or reliability.
Current guidance labels Antigravity support experimental, validated through CLI;
App and IDE were not separately tested, and global placement remains untested.
The original reports preserve their earlier support label and all as-run limitations.

### November 17 Cursor CLI observation

The [Cursor CLI trial record](../evals/cursor/2026-11-17-free/README.md)
(evidence ID `cursor-free-compat-2026-11-17`) ran seven fresh print-mode sessions
once each. It used Grok 4.7 256K Medium on one existing Cursor Free account, with
unchanged core **0.2.7** and adoption **0.1.16**. All seven exited successfully
with no quota or payment error. Adoption content, unnamed refresh, ordinary
implementation with an unprompted context update, fresh resume, a read-only audit
and an unchanged repeat adoption all met the frozen rubric; a typo-only control
read no skill. **S1 and S6 do not meet the frozen direct-read loading criterion**:
no tool call read the adoption `SKILL.md`, and slash injection is inferred only.
Cursor read the core skill from an existing `~/.claude/skills` installation. Fresh
installation, native instruction loading, interactive and desktop use, other
models and repeatability are untested. The CLI updated itself during the first
case, so results span two builds. An earlier attempt with a model listed but not
available on Free is retained as a failure. Shell was denied, so Cursor did not
run its own tests; a separate harness run passed 2/2. Audit accuracy was only
partly checked. This was the basis for the earlier experimental Cursor support.
The editor was not separately tested. Expected editor compatibility relies on Cursor
documenting the [same rules system and modes](https://cursor.com/docs/cli/using)
and [Agent Skills](https://cursor.com/docs/skills), rather than an editor trial.

### November 14 public-project documentation study

The [report](evaluation-2026-11-14-public-project-docs.md) compares
original docs, ordinary Markdown writing and explicit Context Docs adoption on
three pinned public projects. All 21 sessions and both grading passes completed.
Useful cited correct answers out of six, per project, are **0/4/3–4**, **0/3/2**
and **0/3/2** (original / ordinary / Context Docs). Partials are separate; the
range reflects grading disagreement. All conditions score 2/2 on bounded unknowns.
Context Docs did not outperform ordinary writing on this metric. Two unresolved
key/question disputes and all single-pass document-audit flags remain visible,
including the audit's missing method-authority evidence. The
[portable evidence](../evals/results/2026-11-14-public-project-docs/README.md)
retains answers, documents, source, grades and derivation limits. This small,
same-model AI assessment does not measure human/novice effort or the convenience
of a ready-to-apply standard. The owner-authorized [website presentation](https://context-docs.com/experiments/public-project-docs/)
is published from `2fcc0e9`; the [deployment summary](../site/README.md#latest-deployment)
owns verification and limits. No new release was published.

### November 13 Markdown-maintenance comparison

The [November 13 report](evaluation-2026-11-13-markdown-maintenance.md)
reports three synthetic case pairs using released **0.2.7 / 0.1.16**. All twelve
subject sessions and two-pass grading completed. Recovery scores (ordinary /
Context Docs, out of four) are **3/2, 2/2 and 2/1**; all six proposed
continuations score **2/2**. One missing required read capture excludes the
Context Docs B cell, so there is no clean three-pair mean. Its notes also lose
one owner-report qualification; that loss is separate from the read exclusion.
The [portable evidence extract](../evals/results/2026-11-13-markdown-maintenance/README.md)
retains all scores, per-fact reasons and limits. This maintainer-run, same-model
comparison establishes neither a method advantage nor general equivalence or
disadvantage. It did not measure newcomer setup effort or the value of adopting
a ready-made standard. The owner authorized publishing the report and its website presentation; no new release or experiment is selected.

### User feedback and owner confirmation

The November 7 [anonymous feedback](../evals/user-feedback/README.md#anonymous-early-feedback)
contains four individual responses and one team response. All five describe useful
continuity and an intention to keep using Context Docs. Reported friction includes
transferring context with code, prompting a refresh, correcting a stale note and
trimming a long decisions log. The owner separately
[confirmed human-observed usability and actual cross-machine use](../evals/user-feedback/README.md#owner-confirmation).
These are meaningful reported outcomes, without supplied session traces, exact
package/client versions or measured comparative effort. Use of the frozen r1
materials and completion of its scored procedure remain unestablished.

### Focused agent checks and the source candidate

- The [two directed implementation handoffs](../evals/handoff/2026-11-07-cross-client/README.md)
  use published **0.2.7 / 0.1.16** in four fresh native sessions: one
  Codex → Claude Code case and one Claude Code → Codex case. Receiving sessions
  recover the API/browser split and rationale from saved files and finish the
  browser work. Separate coordinator API and actual-download checks pass. Subjects
  do not run tests; both Codex runs retain an initial `pwd` outside the tighter
  command restriction. These guided same-checkout cases are not unchanged full
  walkthrough passes, independent grading, Git transfer or comparative savings.
- The [local Git-transfer handoff](../evals/handoff/2026-11-07-git-transfer/README.md)
  used released core **0.2.6** and adoption **0.1.15** in two fresh Claude sessions.
  The reader recovered all eight frozen content criteria after a hash-equal
  transfer and changed no files. This was one synthetic documentation case on
  one host, not a test on different physical machines, application implementation
  or observed participant behavior. Codex authored and scored it; no comparator
  or independent grading was used.
- The [stale dependency note check](../evals/stale-note/2026-11-07/README.md)
  used unreleased source core **0.2.7**. An ordinary explicit refresh corrected
  stale dependency/setup claims and retained rationale and a missing-fixture
  blocker; all six frozen criteria passed. The participant's reported miss was
  not reproduced and its cause remains unknown. This single synthetic case did
  not require a skill fix and does not establish spontaneous maintenance or
  general reliability. Its two passing application unit checks verify the small
  fixture, not Context Docs' effectiveness.
- The [instruction-simplification candidate](../evals/simplification/2026-10-26/README.md)
  covers then-unreleased core **0.2.7** and adoption **0.1.16** in three fresh Codex
  sessions and a separate three-session Claude extension. Focused refresh and
  file-preservation checks pass on a reused, guided fixture. The Codex adoption
  report's loading confirmation remains unverified; Claude instruction events
  support loading in those sessions only. There was no fresh-adoption test,
  matched baseline, independent grading or user-benefit measurement. The source
  study predates publication and remains separate from the frozen released-package trial.

These records preserve their own version, method and evidence limits. Neither
the self-reports nor the synthetic checks establish comparative effort savings
or a skill-specific accuracy advantage. This overview adds navigation and a
qualified summary; it does not rerun or regrade any study.

### Earlier focused studies

The October 26 [refresh baseline](../evals/refresh/baseline-0.2.6-2026-10-26/README.md)
tests unchanged published core 0.2.6 on one synthetic adopted project with
accumulated drift. Of two fresh Codex sessions, requested Sol 6.1 at High, the
first repairs stale claims while preserving decision/implementation differences,
narrow check scope, blockers and an uncommitted note; the second leaves all 19
project files unchanged. Opus reviewed the evaluation design; Codex authored and scored
the outcomes. This explicit-path, one-client case has no ordinary/no-skill
control and establishes no general reliability or user benefit. It supports
documenting a refresh prompt without changing the skill; static checks remain
separate from native behavior.

The [audience/destination pilot](../evals/results/2026-10-10-audience/README.md) and
[public-history comparison](../evals/results/2026-10-10-public-history/README.md)
retain their individual outcomes, errors and review disagreements. These authored
studies do not establish effort savings for users new to context management.

The v0.2.x records cover [Markdown progress](../evals/progress/smoke-2026-10-16/README.md),
[visual paths](../evals/progress/smoke-0.2.1-2026-10-16/README.md) and
[default inline adoption](../evals/progress/adoption-default-2026-10-16/README.md).
Later focused smokes retain these qualifications:

- [Concise progress, v0.2.3](../evals/progress/smoke-0.2.3-2026-10-17/README.md):
  both clients pass the progress checks; Codex violates the permitted write scope
  by creating and removing a temporary hash file whose prior state is unknown.
- [Clarity, v0.2.4](../evals/clarity/smoke-0.2.4-2026-10-17/README.md):
  saved-Markdown checks pass in both clients; Claude's final chat report adds an
  unsupported gendered pronoun. No comprehension gain is established.
- [Shared-file coordination, v0.2.5](../evals/concurrency/smoke-0.2.5-2026-10-17/README.md):
  both respect ownership and handoff and recover from the forced stale edit;
  Claude retries its own second mismatch without rereading, and Codex corrects a
  read-only checking error. The separate
  [installed smoke](../evals/installed-skills/2026-10-18-concurrency-v025/README.md)
  passes one forced mismatch per client; it does not retest or clear those earlier
  qualifications. The [offline diagnostic](../evals/concurrency/offline-2026-10-17/README.md)
  records forced filesystem/tool outcomes separately from native sessions.
- [Metadata filtering and portable references, v0.2.6](../evals/content-filtering/smoke-0.2.6-2026-10-19/README.md):
  both clients pass visible saved-Markdown checks. Claude cannot locate an unlinked
  private note with the restricted tools, leaving incoming-note filtering untested
  in that candidate run. In the separate
  [installed smoke](../evals/installed-skills/2026-10-19-filtering-v026/README.md),
  both read the explicitly named note and pass focused filtering, portability and
  context-quality checks. Claude's five failed reads while finding the public
  report remain recorded; it does not reread its edits, which Sol checks separately.
  The installed run does not repair the candidate outputs or clear the earlier gap.
  Both runs are guided, author-scored checks; no general privacy guarantee is established.

These guided, author-scored cases do not establish implicit loading, automatic
everyday reliability or user benefit. The concurrency checks do not establish
simultaneous-writer safety or general conflict prevention. Original outputs and
their study-specific limits remain authoritative in the linked records.

Current work prioritizes daily use and focused fixes when concrete issues arise.
Broader claims would need independently contributed cases or histories, independent
review with condition labels concealed, and evidence of the intended users' effort
and outcomes. Claims about downstream reader benefit also need verified context
reading. These are requirements for stronger evidence, not prerequisites for
ordinary use. See the [contribution packet](../evals/external-validation/README.md).

## Real-repository use: separate observations

The [October 26 refresh observations](refresh-observations-2026-10-26.md) record
one correction and an unchanged repeat in Context Docs, plus two unchanged passes
in private maintainer notes. They were bounded interactions in this ongoing
chat, recorded retrospectively, with no saved per-file hash
manifests. They add no trials or scores to the synthetic refresh evaluation and
establish no general reliability, idempotence or comparative benefit.
The [later paired no-change check](refresh-observations-2026-10-26.md#later-paired-no-change-check)
has separate 13/18-file scopes and a combined 120-link count, retaining the
same-chat and missing-manifest limits. It adds no synthetic trials or scores.

Return to the [project overview](../README.md) or browse the [evaluation scenarios](../evals/README.md).
