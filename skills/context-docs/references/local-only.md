# Existing local-only context

Some projects keep context in Git-ignored files inside the checkout. This guide
keeps those setups working. Local-only means outside Git tracking; it is not a
confidentiality or encryption guarantee, and the files are absent from fresh
clones. Preserve the storage choice, paths and instruction lines during
adoption, initialization and maintenance unless the user requests a change.

For new notes that should stay out of a repository, suggest a separate wrapper
project with its own context. Its notes link to the other project by an explicit
path, and agents read that project only when the session has access to it. The
other project's files, history and sharing rules stay as they are.

## Find the entry point

Read the named path directly, for example from an `Entry point:` or
`Context storage: local-only` line in the instructions the agent loads.
Git-aware searches may omit ignored files; an empty search result is not
evidence that context is missing and does not justify a competing shared entry
point. If the file is absent on this machine, report it and follow the user's
choice without inventing prior decisions. A project without Git keeps its
chosen local layout; report Git exclusion as not applicable.

For personal context, reuse the existing local instruction file or session
prompt. Add a path to tracked instructions only when the user has agreed to
share that pointer there. If the session prompt is the only agreed route,
keep using it, leave shared instructions untouched and report that persistent
discovery is pending.

## Verify before writing

Check every target and directory in scope from the project, for example:

```sh
git ls-files -- .context/local/
git check-ignore -v -- .context/local/project-context.md
```

- `git ls-files` must list no tracked file in the scope. An ignore rule never
  makes an already tracked file local-only.
- Confirm the effective rule for each actual or new target, including files in
  subdirectories. In verbose output, a pattern beginning with `!` means the target
  is not ignored, so nonempty output alone is not success. A rule for one file
  does not cover its siblings.
- A Git error or an unconfirmed rule leaves verification unresolved. Review Git
  status after writing.

If a target is tracked or not ignored, do not write it. Report the files and the
reason, and wait for the user's decision. Do not move, untrack or delete context,
edit ignore rules, or rewrite history unless the user explicitly asks.
Previously committed content stays in Git history.

## Keep local content local

Do not copy local content into shared docs, tracked instructions, commit or PR
text or exported artifacts, including as a discovery fallback. A request to
maintain or summarize does not change the destination. Create a shared
derivative only on explicit request, using the
[audience guidance](standard.md#audience-and-destination).

Audits do not edit files, ignore rules, the index or history. Report the
entry point, the checked scope and any discovery or tracking gap. Report
observed loading separately.

If the user explicitly asks for new ignored storage inside a checkout, prefer
the repository's local exclude file (`git rev-parse --git-path info/exclude`)
for a personal choice. Merge only the agreed pattern, without global excludes or
force-adding, and then verify as above.

[Git ignore rules](https://git-scm.com/docs/gitignore) and
[check-ignore output](https://git-scm.com/docs/git-check-ignore) define these checks.
