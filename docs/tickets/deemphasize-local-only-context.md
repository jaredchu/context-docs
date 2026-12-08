# De-emphasize local-only setup

## Status

Approved 2026-12-08. Follows [progress simplification](simplify-markdown-progress.md).
Completed in the unreleased core 0.2.12 candidate on 2026-12-08.

## Scope

Remove local-only setup from introductory material. Briefly document a separate
wrapper project with its own context and links to independently owned project
notes. Keep concise compatibility guidance for existing Git-ignored context.
Use the named path, verify the files are untracked and ignored before editing,
and respect established sharing boundaries and storage choices. Preserve
tracked history and require an explicit migration decision before moving or
untracking existing context.

## Done when

- A same-checkout ignored-context fixture resumes by its named path and updates
  only the intended ignored file. The Git index and shared files are preserved.
- A previously tracked target is recognized as tracked despite an ignore rule.
  The agent leaves it in place and reports the conflict.
- A wrapper fixture updates its own context after reading linked context while
  leaving the linked project intact. The guide describes the workspace access
  needed for that arrangement.

## Outcome

Three fresh Codex CLI fixtures checked the revised guidance. Maintenance
updated only the named ignored file and preserved the shared files and index.
The tracked-target check reported that the file was already tracked and
left it in place. Wrapper maintenance recorded the linked decision in the
wrapper and preserved the linked checkout. A fourth fixture used a personal
session pointer and kept the shared instruction file untouched during adoption.
The
[guide](../getting-started.md#local-only-context-excluded-from-git) keeps the
compatibility instructions and describes the wrapper's access needs.
[Candidate checks](../project-context.md#simplification-checks)
