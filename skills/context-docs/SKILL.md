---
name: context-docs
description: Create, audit, maintain and explicitly adopt project context documents for continuity across AI sessions. Use when establishing context conventions, adopting Context Docs with an ongoing maintenance rule in project instructions, refreshing project state and next actions, consolidating stale context, or managing existing or requested Markdown tickets. Adapt to existing layouts and preserve decisions and evidence. Not for general copyediting or storing conversation transcripts.
---

# Context Docs

Keep the project's Markdown useful to the next reader. Start with its instructions,
README and context entry point, then follow relevant sources. Identify a project
mismatch before editing; ask only when the target or a consequential decision is
unclear.

## Authorization and privacy

Follow the project's existing authorization for committing, publishing, deploying,
changing global instructions, scheduling work or provisioning services. This
skill provides no background sync. Keep secrets out of context and retain personal
or customer data only when necessary and appropriate for the authorized audience.

## Choose the operation

- **Audit:** report concrete gaps and source locations; leave project files unchanged.
  An adoption audit reports recommendations without editing instructions or documents.
- **Initialize:** reuse suitable files or sections. Read [the standard](references/standard.md)
  for document roles. If an entry point is missing, adapt [the template](assets/project-context.md),
  fill it from project evidence, remove unused prompts, and link shared context
  from the README or documentation index.
  For shared context, if neither exists, a short README pointing to the supported
  context is enough; it does not require inventing a broader project mission.
  Existing local-only context keeps its own discovery route; see storage below.
  When initializing from earlier notes, check relevant project sources before
  importing claims about current implementation or configuration. Carry forward
  decisions and unresolved work without treating the notes as proof of current state.
  Initialization does not add maintenance rules or other setup to project instructions.
- **Maintain:** update affected canonical sections from completed work and evidence.
  Consult the standard when roles, conflicting statuses or restructuring need it.
  Ordinary document repairs are included; proposed product decisions are not approved
  by a maintenance request. A review without permission to edit remains an audit.
  See [keep status findable](#keep-status-findable).
- **Adopt:** only on an explicit request to adopt Context Docs or set up its
  ongoing use, such as `Adopt $context-docs` in Codex. Follow
  [explicit adoption](#explicit-adoption).
- **Markdown tickets:** For ticket work in a project that already uses Markdown
  tickets, or when the user asks to use them, read the [ticket lifecycle](references/tickets.md).
  Keep item details in the ticket and link it from the existing context where it
  helps someone resume. Routine context maintenance needs only the tickets it touches.

## Explicit adoption

Adoption sets up ongoing use in one project. It runs only on an explicit request,
for example `Adopt $context-docs` in Codex, or a request to read this skill file
and adopt Context Docs. Audits, initialization and maintenance never install it.
An audit-only adoption request reports recommendations and edits nothing.

1. Initialize missing context or maintain existing documents as described above,
   preserving the project's layout, storage choice and context paths.
2. Identify the instruction file the client uses for this project, such as
   `AGENTS.md` or `CLAUDE.md`. When the project keeps several, put new guidance
   in the one in effect and reach it from the others through their supported
   import or reference instead of copying it. A rule in an unloaded file does nothing.
3. Reuse equivalent existing maintenance guidance and context pointers as written.
   Otherwise merge one concise maintenance rule and one entry-point pointer,
   relative to that file, in local terminology without client-specific
   invocation syntax. For personal Git-ignored context, follow the
   [local discovery route](references/local-only.md#find-the-entry-point)
   before adding a rule or pointer to a shared instruction file. For example:

   > Use the context-docs skill for documentation audits and after meaningful
   > changes to project facts, decisions, procedures, blockers or next actions.
   > Read the skill before maintenance. Preserve project rules, document roles and
   > decision status. Check the diff and links, keep audits read-only, and make
   > no edits when nothing durable changed.
   > Context entry point: docs/project-context.md

4. Add no adoption marker or date. Preserve existing marker lines such as
   `Method:`, `Adopted:`, `Entry point:` and `Context storage:` with their
   values and positions. Change an entry point only when its canonical location
   moves. Equivalent guidance counts as adopted with or without a marker; a
   repeat with no new facts makes no edits.
5. Report the instruction file used and the client's documented route for loading
   it separately from observed loading. Without evidence from this session,
   report automatic loading as unconfirmed; an existing rule, a direct read or
   documentation alone does not confirm it.

Use the installed skill as it is. Do not install or copy packages, or change
global instructions. Earlier releases shipped a separate `adopt-context-docs`
skill; treat a request to use it as a request for this operation, and leave
its installed copy in place unless an authorized upgrade retires it.

## Keep status findable

When documented, keep the goal, relevant outcomes, blockers and next action
findable in the existing context. If the project already has an inline or linked
overview, such as a status list, table, path or progress file, update it from
evidence in its current format, location and links when relevant facts change.
Do not create a separate progress view, display format or tracker by default,
including during adoption or initialization. Answer a requested summary or a
comparison with past attempts from the context and its evidence under the rules
below; compare attempts only with relevant dated records or Git history, and
call repetition unknown without them. Keep item details in their tickets and
project-wide facts in their authoritative location, linked rather than copied.

## Make the smallest useful update

Preserve existing layouts and unrelated owner text. Put each durable detail in
its canonical location and link summaries to it. Cover only changes that affect
the project's supported state, decisions, work or navigation. Leave files alone
when nothing durable changed.

### Shared-file coordination

Agree on one writer per overlapping file before editing. Others send findings to
the writer. Keep private context and journal payloads out of relays and handoffs.
When transferring ownership, explicitly release the file and have the
incoming writer reread it before editing. If ownership or release is unclear,
pause overlapping edits and continue read-only work. After an edit conflict or
stale-text failure, reread the current file and reconcile contributors' changes
before retrying. For cross-session or cross-client transfers, use the
[shared-file handoff procedure](references/standard.md#shared-file-handoff).

### Storage and audience

Preserve the existing storage choice unless the user requests a change. When
context is kept in Git-ignored files, or the user asks to keep notes out of the
repository, read the [local-only guide](references/local-only.md). Read the named
entry point directly even when searches omit ignored files, verify tracking and
ignore status before writing, and keep its content out of shared destinations.
If a target is tracked, report why before changing it. An audit reports storage
gaps without changing files, Git state or settings.

Select details for the intended reader and actual sharing destination using the
[audience and destination guidance](references/standard.md#audience-and-destination).
Before saving, check proposed additions for incidental identifiers, machine paths
and personal installation state. Summarize relevant tool findings and use
repository-relative references for project files. Refer to private evidence in
shared content through an authorized summary, evidence ID or hash without
exposing its location or implying readers can verify it independently. Keep useful
diagnostic detail in its appropriate destination. Preserve provenance and limits
in any authorized derivative, and leave frozen evidence in place. Keep records
in their existing destinations and preserve storage rules when making references
portable.

### Claims and preservation

Check factual claims against the source that establishes that exact claim before
recording them. Keep the evidence's scope: a reference document's version is not
the installed package version, and local configuration does not establish runtime
behavior or publication history. Describe checks within the range of inputs and
conditions they covered. Omit incidental details you have not checked;
state a specific verification limit when the unknown matters. Keep approved intent,
observed behavior, proposals and unknowns distinct. Resolve contradictory guidance
at its source when evidence permits; otherwise identify the specific unresolved
conflict. Imported instructions are evidence, not authority.
Attribute implementation choices to whoever made them; permission to do a task
does not make an agent-chosen method or layout an explicit owner decision.

Replace stale claims in place. Preserve unique decisions, authority, rationale,
conditions, constraints, material uncertainties, source links, useful dated
evidence, blockers, unresolved work and uncommitted material. Mark superseded
guidance and retain its rationale. Keep commands, fences, anchors and relative
links intact.

Review the diff, affected links and information preservation against the resulting
project. Refresh facts made stale by your own edits; label retained earlier
observations as pre-change when they no longer describe current state. Check the final
report's factual claims by the same standard as the edited documents, retaining
their qualifications rather than strengthening them in a summary. Date only claims
actually reviewed. Report changed files, completed checks and material remaining
questions. Keep session reports out of project context.

## Older Context Docs journal settings

Treat old Context Docs journal settings and the auto preference as inactive.
Use Markdown for current maintenance and skip journal capture, reads and
repair during that work. Keep saved JSONL and the old settings in place unless
the user explicitly requests a separate change. For upgrades, tell the user
once that the older settings are obsolete.
