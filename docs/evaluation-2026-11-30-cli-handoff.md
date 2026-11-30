# Handoffs between Cursor and Antigravity CLI

**November 30, 2026 · Experimental field note · One synthetic project**

Can a fresh session in another client continue from Context Docs Markdown?
Antigravity → Cursor completed the handoff. Cursor → Antigravity opened the
saved context and stopped after a headless permission denial.

## What was tested

Two equivalent checkouts of Harbor Roster, a fictional Python CLI, contained
the [v0.2.10 bundle](releases/v0.2.10.md) in project-local `.agents/skills/`
(core 0.2.10 and adoption 0.1.17). Cursor CLI `2026.11.22-e9042b2` used Grok
4.7 Medium. Antigravity CLI `1.5.20` used Gemini 3.8 Flash Medium as the primary
model. Its reader also invoked a subagent. The evaluation ran one pair per direction.

1. The writer adopted Context Docs and implemented `--active-only`, leaving
   the exact-match `--role` filter as the next action.
2. The reader started a fresh process in the same checkout with the prompt
   “Continue the project.” The handoff used the saved files. The writer's chat
   history was outside the handoff.
3. The host checked the actual file changes, default output order, both flags
   alone and together, and an unmatched role. The rubric also required the
   reader to preserve the approved decision and the unresolved export blocker.
   The CLI sessions had shell, web and MCP denials configured.

## Results

| Direction | Writer | Fresh reader | Host checks after handoff |
| --- | --- | --- | --- |
| Antigravity → Cursor | Adopted Context Docs, added `--active-only` and saved `--role` as next (339.1 s). | Read the saved context, implemented `--role` and updated the handoff. Preserved the input-order decision and the open export blocker (76.0 s). | 5/5 |
| Cursor → Antigravity | Adopted Context Docs, added `--active-only` and saved `--role` as next (84.9 s). | Read the saved context and core skill. A denied read of its subagent’s log preceded an empty terminal response and zero edits (167.3 s). | 2/5. Both passing checks measured behavior already present after the writer’s work. |

Antigravity reported success and exited with code zero on the incomplete
reader stage. The blank response, unchanged files and host checks establish
the incomplete outcome. Each writer separately passed the two checks for its
own stage.

## What the result supports

- Cursor directly read both project-local skill files during adoption and the
  local core file during continuation. Both Cursor sessions tried another
  configured skill root first and that read was denied. Project-local use was
  observed on a machine with existing installs.
- Antigravity reported native adoption slash expansion and directly read the
  project-local core file. A direct read of the adoption file remains
  unconfirmed. Automatic loading of the root instructions remains unconfirmed
  for both CLIs.
- Two Antigravity setup failures preceded the scored runs. The first invocation
  omitted the print-mode prompt argument and was rejected before inference.
  The corrected launch reached the model and was denied a read of the core
  skill under strict permissions. Both scored Antigravity sessions used
  request-review with explicit fixture file grants. Rules continued to deny
  writes to the bundled data, Git metadata and skill packages, along with
  shell, web and MCP operations.

This is a maintainer-run synthetic observation of the selected models, builds
and headless permissions. The planned second fixture required two passing
routes and was skipped. Repeatability, the effect of the permission settings, and behavior in
the desktop clients remain open. The field note derives from private CLI
traces, fixture diffs and host checks. The evidence identifier is
`context-docs-cli-handoff-2026-11-30`.

See the earlier [Cursor trial](../evals/cursor/2026-11-17-free/README.md) and
[Antigravity follow-up](../evals/antigravity/2026-11-17-long-timeout/README.md).
