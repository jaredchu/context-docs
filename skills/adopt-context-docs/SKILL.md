---
name: adopt-context-docs
description: Adopt Context Docs in a new or existing project and add its ongoing maintenance rule to the project's agent instruction file, such as AGENTS.md or CLAUDE.md. Use for project setup or adoption requests; use context-docs directly for routine maintenance or audits.
---

# Adopt Context Docs

Apply the sibling [context-docs skill](../context-docs/SKILL.md)
to the current project and establish ongoing use. Before editing project files,
read the sibling skill and its [version](../context-docs/VERSION). Adoption
requires core 0.2.11 or later and the linked core resources. If the sibling is
missing, older or incomplete, report the dependency gap and stop setup.

Apply core's maintenance rules throughout setup, including its
[authorization and privacy](../context-docs/SKILL.md#authorization-and-privacy),
[shared-file coordination](../context-docs/SKILL.md#shared-file-coordination) and
[storage and audience rules](../context-docs/SKILL.md#storage-and-audience).

Initialize missing context or maintain existing documents through core. For an
explicit local-only request or an existing local-only setup, use core's
[local-only guide](../context-docs/references/local-only.md) for storage verification
and discovery before writing. Installation, upgrade and repeat adoption alone do
not select local-only storage.

Use the core skill's [Markdown progress guide](../context-docs/references/progress.md)
during adoption. By default, create a simple inline visual path in a suitable
existing context section when a documented goal and supported work/status or
next-step facts make it useful. Reuse an existing progress view in its current
location and format instead of adding another. Follow the guide's adoption rules
for concise overviews with linked evidence, sparse context and preserving
authoritative details and the existing layout. Favor an overview over test/review
chronology when creating a view; do not reshape an established view merely to shorten it.
Refresh the view through core after meaningful changes during everyday work;
the user need not ask for each update.

Add or update a concise rule in the instruction file this project's agent actually
loads, merging with existing guidance rather than duplicating it. Check the
expected instruction path against the observed client version and settings.
Distinguish documented loading behavior from evidence that a session loaded the
file automatically. Report automatic loading as unconfirmed, including during
audits, whenever session evidence is missing. An existing rule, a direct read
or documented client behavior alone cannot confirm loading in that session.
`AGENTS.md` and `CLAUDE.md` are both common; clients can load different files. When the
project keeps several, add the rule to the one in effect and make it reachable
from the others by their supported reference or import, instead of maintaining
separate copies. A rule placed in an unloaded file silently does nothing.
Preserve existing equivalent guidance as written. For newly added maintenance
wording, adapt this example to local terminology without client-specific
invocation syntax:

> Use the context-docs skill for documentation audits and after meaningful changes
> to project facts, decisions, procedures, blockers or next actions. Read the skill
> before maintenance. Preserve project rules, document roles and decision status.
> Update affected canonical sections and check the diff, links and information
> preservation, keeping any existing progress view current without duplicate
> tracking. Keep audit-only requests read-only; make no bookkeeping edits
> when nothing durable changed.

Reuse the installed skills; do not create duplicate packages or change global
instructions. If the user requests audit-only, report adoption recommendations
without editing instruction files or documents. Existing equivalent setup
may require no changes. Follow core's
[older journal settings rule](../context-docs/SKILL.md#older-context-docs-journal-settings).
When adding or updating maintenance guidance, omit journal setup and preserve
existing journal settings and files as core directs.

Review the resulting diff, affected links and information preservation before
recording adoption. Once the setup is complete, add or reuse one small marker beside
the maintenance rule in that instruction file:

```text
Method: context-docs
Adopted: YYYY-MM-DD
Entry point: path/to/context.md
```

When creating a new maintenance section, prefer a `Context maintenance` heading,
followed by the adoption marker, then maintenance instructions. Preserve existing
equivalent sections and marker positions; do not rearrange them solely for
formatting consistency.

Use the actual context entry point, relative to that instruction file; a README
section is also valid for shared context. For local-only adoption, record
`Context storage: local-only` beside the marker only in an existing local
instruction location or an explicitly agreed shared pointer location. If neither
is established, use the agreed session prompt and report the persistent discovery
gap; do not insert a marker into shared instructions as a fallback. Preserve
equivalent existing wording and avoid a public README link to an ignored target.
The marker records intent; separately verify tracking, ignore status and
instruction loading, reporting an unresolved setup without claiming it is complete.
For new adoption, use the current date. Preserve an existing
adoption date and equivalent marker rather than adding another. When adding a
marker to previously adopted guidance, use a supported original date or `unknown`
if none is recorded; do not invent the history. For setup records, if equivalent
maintenance guidance and context already exist, add only the missing marker. Preserve the guidance's
wording; a missing marker alone is not a reason to reinitialize or rewrite it.
Update the entry point only when its canonical location changes. Do not mark
incomplete setup as adopted or add a marker during an audit-only request. Existing
projects without markers may still follow the method; the marker records adoption,
not document accuracy or freshness.

Review the marker and its target along with the final diff. Report changes,
verification and unresolved questions, including whether ongoing guidance and
the marker were added, reused or remain incomplete.
