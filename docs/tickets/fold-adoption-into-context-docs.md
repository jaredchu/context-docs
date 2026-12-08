# Fold adoption into Context Docs

## Status

Approved 2026-12-08. First in the [simplification sequence](../project-context.md#current-focus).

Completed in the unreleased core 0.2.12 candidate on 2026-12-08.

## Scope

Move explicit adoption into the core skill. “Adopt $context-docs” is the Codex
request. Document an explicit project-skill read for Claude Code. Keep one
ongoing maintenance rule and one context entry-point pointer in the project
instructions the client uses. Stop creating formal adoption markers. Preserve
existing markers, dates, equivalent instructions and context paths. Keep audits
read-only and ordinary initialization free of persistent setup.

Retire the separate installable skill from the next bundle. Explain the old
invocation's replacement and how to retire its installed copy during an
authorized upgrade. Keep the published v0.2.11 route and evidence available.
Cover package checks, installer guidance and active website references. Leave
publication and installed upgrades to their own authorization.

## Done when

- A single candidate skill supports explicit adoption in Codex CLI and
  Claude Code. Fresh adoption adds one rule and entry point without a dated
  marker. Repeat adoption preserves equivalent instructions and legacy markers.
- Ordinary initialization and audits do not install a maintenance rule.
  Report actual instruction-loading evidence separately from documented routing.
- Package and site checks handle the candidate and its published predecessor.
  Document the paths checked and record the observed client results.

## Outcome

Fresh Codex CLI and Claude Code fixtures each added one maintenance rule and
one context pointer without creating a dated marker. The repeat fixtures
preserved existing guidance and legacy markers byte for byte. A separate
Codex initialization and read-only audit left project instructions untouched.
The checks used an explicit skill request or read. Automatic loading remains
unverified for the candidate.

The static check found one candidate package. Site tests covered the
published v0.2.11 install route, and older adoption harnesses rebuilt from
the tagged pair. See the [candidate checks](../project-context.md#simplification-checks)
and [progress simplification](simplify-markdown-progress.md).
