# Upgrades from older Context Docs releases

## Separate adoption skill

Earlier releases shipped a separate `adopt-context-docs` skill. Treat a request
to use it as a request for [explicit adoption](adoption.md), and leave its installed
copy in place unless an authorized upgrade retires it.

## Older Context Docs journal settings

Treat old Context Docs journal settings and the auto preference as inactive.
Use Markdown for current maintenance and skip journal capture, reads and
repair during that work. Keep saved JSONL and the old settings in place unless
the user explicitly requests a separate change. For upgrades, tell the user
once that the older settings are obsolete.
