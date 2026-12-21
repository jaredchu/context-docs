# Explicit adoption

Adoption sets up ongoing use in one project. It runs only on an explicit request,
for example “Adopt Context Docs for this project”, or a request to read this skill file
and adopt Context Docs. Audits, initialization and maintenance never install it.
An audit-only adoption request reports recommendations and edits nothing.

1. Initialize missing context or maintain existing documents using the [core skill](../SKILL.md),
   preserving the project's layout, storage choice and context paths.
2. Identify the instruction file the client uses for this project, such as
   `AGENTS.md` or `CLAUDE.md`. When the project keeps several, put new guidance
   in the one in effect and reach it from the others through their supported
   import or reference instead of copying it. A rule in an unloaded file does nothing.
3. Reuse equivalent existing maintenance guidance and context pointers as written.
   Otherwise merge one concise maintenance rule and one entry-point pointer,
   relative to that file, in local terminology without client-specific
   invocation syntax. For personal Git-ignored context, follow the
   [local discovery route](local-only.md#find-the-entry-point)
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

Use the installed skill as it is. Do not install, copy or remove packages
or change global instructions. For the retired standalone skill, see [upgrades](upgrades.md).
