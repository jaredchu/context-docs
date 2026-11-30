# Grok Build CLI check

On December 1, 2026, one macOS check used Grok Build **1.0.96** (stable,
`d7d7ffad0170`) and the published Context Docs **v0.2.10** bundle
(core 0.2.10 and adoption 0.1.17).

The [installation command](../../../docs/getting-started.md#grok-build-experimental)
fetched the published tag, installed complete skill folders under
`.grok/skills/`, and printed both version numbers. A separate synthetic Git
project used the same folders from the tag to check discovery. Before folder
trust, `grok inspect --json` listed user-level copies of both skills and no
project instructions. Running `grok --trust inspect --json` reported both
skills from `.grok/skills/` and the root `AGENTS.md` as a project instruction
source. A separate installation fixture confirmed that a later plain inspection
reported the same project sources after trust was saved.

## Headless adoption and handoff

The fixture had a README linked to `notes/context.md`, an existing decision,
blocker and next action, and a unique verification marker in `AGENTS.md`.
The completed sessions used the `grok-4.7-build` model with low effort,
a workspace sandbox and restricted tools.

- The first adoption attempt used `--permission-mode acceptEdits` and allowed
  `read_file,grep,list_dir,search_replace`. It read both project-local skills.
  Its edit was cancelled and the project instructions stayed unchanged. A fresh retry
  with `--permission-mode dontAsk` and `--allow 'Edit(./AGENTS.md)'` ran
  an explicit adoption prompt. It read both `SKILL.md` files and added
  the maintenance rule, adoption date and existing entry point to
  `AGENTS.md`. The previous instruction and saved context were preserved.
- A separate read-only session used `--permission-mode dontAsk` and limited its
  built-in tools to `read_file,grep,list_dir`. It was asked to use the startup
  instructions and read the entry point. It returned the original verification marker, the
  new maintenance rule and the path without a tool read of `AGENTS.md`. It
  read only `notes/context.md`, then correctly reported the storage decision,
  the blocked import and the read-only preview as the next action. The README,
  instructions and saved context matched their pre-session checksums.

This is one synthetic fixture with explicitly requested adoption and resume.
Adoption edited `AGENTS.md` for an existing entry point. Creating new context or
adding an inline progress view was outside the edit scope. Interactive slash
expansion, unprompted skill selection, ongoing maintenance after an implementation
task and repeatability across versions were outside this check.
