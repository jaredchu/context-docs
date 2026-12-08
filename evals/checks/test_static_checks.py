"""Regression tests for package portability and current version agreement."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import static_checks as checks


class StaticChecksTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        override = patch.object(checks, 'ROOT', self.root)
        override.start()
        self.addCleanup(override.stop)
        for name, required in checks.SKILLS.items():
            self.write(f'skills/{name}/SKILL.md',
                       f'---\nname: {name}\ndescription: Synthetic test skill.\n---\n')
            for relative in required:
                self.write(f'skills/{name}/{relative}', 'Synthetic fixture.\n')
            self.write(f'skills/{name}/VERSION', '0.1.2\n')
        self.write('README.md', '**Status: unreleased candidate, core skill v0.1.2; '
                   'published core skill v0.1.1.**\n\nHistorical adoption skill v0.1.3.\n')
        self.write('CHANGELOG.md', '# Changelog\n\n## context-docs 0.1.2 — unreleased\n'
                   '\n## adopt-context-docs 0.1.3 — retired\n'
                   '\n## context-docs 0.1.1 — historical\n')
        self.add_link('skills/context-docs/SKILL.md', 'references/standard.md')
        self.add_link('skills/context-docs/references/standard.md', '../assets/project-context.md')

    def write(self, relative, body):
        target = self.root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body)

    def add_link(self, relative, target):
        source = self.root / relative
        source.write_text(source.read_text() + f'\n[Reference]({target})\n')

    def failures(self, check):
        failures = []
        check(failures)
        return failures

    def make_tables(self):
        body = ''
        for name, path in checks.TABLES.items():
            table = '| Result | Value |\n| --- | --- |\n| kept | 1 |\n'
            self.write(path, table)
            body += f'<!-- {name}:start -->\n{table}<!-- {name}:end -->\n'
        self.write(checks.TABLE_DOCUMENT, body)

    def test_moved_result_tables_match_artifacts(self):
        self.make_tables()
        self.assertEqual([], self.failures(checks.check_tables))

    def test_missing_result_document_is_reported(self):
        self.assertTrue(any('missing result table document' in x
                            for x in self.failures(checks.check_tables)))

    def test_missing_table_marker_and_changed_score_are_rejected(self):
        self.make_tables()
        doc = self.root / checks.TABLE_DOCUMENT
        doc.write_text(doc.read_text().replace('quality-table:start', 'missing:start'))
        self.assertTrue(any('missing quality-table markers' in x
                            for x in self.failures(checks.check_tables)))
        self.make_tables()
        doc.write_text(doc.read_text().replace('| kept | 1 |', '| kept | 2 |', 1))
        self.assertTrue(any('differs from generated' in x
                            for x in self.failures(checks.check_tables)))

    def test_missing_table_artifact_is_rejected(self):
        self.make_tables()
        (self.root / next(iter(checks.TABLES.values()))).unlink()
        self.assertTrue(any('has no published artifact' in x
                            for x in self.failures(checks.check_tables)))

    def test_portable_packages_pass(self):
        self.assertEqual([], self.failures(checks.check_skills))

    def test_retired_companion_files_cannot_return(self):
        for relative in ('SKILL.md', 'VERSION'):
            with self.subTest(relative=relative):
                self.write(f'skills/adopt-context-docs/{relative}', 'Restored by mistake.\n')
                self.assertTrue(any('retired package files belong at tag v0.2.11' in failure
                                    for failure in self.failures(checks.check_skills)))
                (self.root / 'skills/adopt-context-docs' / relative).unlink()
        self.assertEqual([], self.failures(checks.check_skills))

    def test_undeclared_package_fails(self):
        self.write('skills/extra-skill/SKILL.md', '---\nname: extra-skill\ndescription: Stray.\n---\n')
        self.assertTrue(any('undeclared installable package' in failure
                            for failure in self.failures(checks.check_skills)))

    def test_repository_only_link_fails(self):
        self.add_link('skills/context-docs/SKILL.md', '../../README.md')
        self.assertTrue(any('../../README.md' in failure for failure in self.failures(checks.check_skills)))

    def test_nested_reference_cannot_escape_package(self):
        self.add_link('skills/context-docs/references/standard.md', '../../../README.md')
        self.assertTrue(any('references/standard.md' in failure for failure in self.failures(checks.check_skills)))

    def test_core_cannot_depend_on_an_undeclared_sibling(self):
        self.write('skills/adopt-context-docs/SKILL.md', 'Former sibling.\n')
        self.add_link('skills/context-docs/SKILL.md', '../adopt-context-docs/SKILL.md')
        self.assertTrue(any('declared sibling dependency' in failure
                            for failure in self.failures(checks.check_skills)))

    def test_symlink_cannot_escape_package(self):
        (self.root / 'skills/context-docs/escape.md').symlink_to(self.root / 'README.md')
        self.add_link('skills/context-docs/SKILL.md', 'escape.md')
        self.assertTrue(any('escape.md' in failure for failure in self.failures(checks.check_skills)))

    def test_absolute_path_inside_package_is_not_portable(self):
        self.add_link('skills/context-docs/SKILL.md', str(self.root / 'skills/context-docs/LICENSE'))
        self.assertTrue(self.failures(checks.check_skills))

    def test_missing_packaged_link_target_fails(self):
        (self.root / 'skills/context-docs/assets/project-context.md').unlink()
        self.assertTrue(any('references/standard.md: link ../assets/project-context.md' in failure
                            for failure in self.failures(checks.check_skills)))

    def test_ticket_reference_must_ship_without_repository_docs(self):
        # No repository example is needed by the installed skill. Even if its
        # routing link were accidentally removed, the resource must ship.
        self.add_link('skills/context-docs/SKILL.md', 'references/tickets.md')
        self.assertEqual([], self.failures(checks.check_skills))
        source = self.root / 'skills/context-docs/SKILL.md'
        source.write_text(source.read_text().replace('[Reference](references/tickets.md)', ''))
        (self.root / 'skills/context-docs/references/tickets.md').unlink()
        self.assertTrue(any('missing packaged file references/tickets.md' in failure
                            for failure in self.failures(checks.check_skills)))

    def test_retired_progress_reference_cannot_return(self):
        self.write('skills/context-docs/references/progress.md', 'Restored by mistake.\n')
        self.assertTrue(any('references/progress.md: retired file belongs at tag v0.2.11' in failure
                            for failure in self.failures(checks.check_skills)))

    def test_current_versions_pass(self):
        self.assertEqual([], self.failures(checks.check_versions))

    def test_generated_local_reports_are_excluded_from_repository_links(self):
        self.write('.local/report.md', '[Draft](missing.md)\n')
        self.assertEqual([], self.failures(checks.check_links))
        self.write('docs/report.md', '[Published](missing.md)\n')
        self.assertTrue(any('docs/report.md' in failure for failure in self.failures(checks.check_links)))

    def test_historical_version_does_not_satisfy_current_declarations(self):
        self.write('skills/context-docs/VERSION', '0.1.1\n')
        failures = self.failures(checks.check_versions)
        self.assertTrue(any('README.md' in failure for failure in failures))
        self.assertTrue(any('CHANGELOG.md' in failure for failure in failures))

    def test_published_or_retired_version_does_not_satisfy_readme(self):
        readme = self.root / 'README.md'
        readme.write_text(readme.read_text().replace('core skill v0.1.2', 'adoption skill v0.1.2'))
        self.assertTrue(any('current status for context-docs ' in failure
                            for failure in self.failures(checks.check_versions)))

    def test_missing_changelog_fails(self):
        (self.root / 'CHANGELOG.md').unlink()
        self.assertEqual(1, len(self.failures(checks.check_versions)))


if __name__ == '__main__':
    unittest.main()
