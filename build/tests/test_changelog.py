import http.client
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
import build_changelog as c

SITE = 'https://example.test'
CONFIG = {'site': SITE, 'lookback_days': 30,
          'plugins': {'demo': {'title': 'Demo', 'labels': ['account-management'], 'match': 'budget'}}}
NOW = datetime(2026, 11, 23, tzinfo=timezone.utc)


def entry(date, title, types='data-types="new-releases"', labels=('account-management',)):
    links = ''.join(f'<li><a href="/changelog/?label={s}">{s.replace("-", " ").title()}</a></li>' for s in labels)
    return (f'<li class="_e_1" data-entry {types} data-labels="{" ".join(labels)}">'
            f'<time datetime="{date}">X</time><span>Badge</span>'
            f'<a href="/changelog/{date}-x/"><span>{title}</span></a>'
            f'<ul>{links}</ul><script>for(let e of [])if(e<1){{}}</script></li>')


def not_found(url):
    return urllib.error.HTTPError(url, 404, 'Not Found', None, None)


class ChangelogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.skill = self.root / 'plugins/demo/skills/demo'
        (self.skill / 'references').mkdir(parents=True)
        self.snapshot('2026-11-13T15:26:07-08:00')
        self.urls = []

    def snapshot(self, committed_at):
        (self.skill / 'references/SOURCE.json').write_text(
            json.dumps({'upstream_committed_at': committed_at}), encoding='utf-8')

    def run_build(self, pages, now=NOW, intro='body'):
        def get(url):
            self.urls.append(url)
            if '/api/article/' in url:
                return json.dumps({'meta': {'intro': intro}})
            year = int(url.rstrip('/').rsplit('/', 1)[1])
            if year not in pages:
                raise not_found(url)
            # A real year page always reaches back to January.
            return f'<ul>{"".join(pages[year])}{entry(f"{year}-01-01", "First", labels=("copilot",))}</ul>'
        with patch.object(c, 'get', get):
            c.build(self.root, CONFIG, 'demo', now, c.Changelog(SITE))
        return (self.skill / 'changelog.md').read_text(encoding='utf-8')

    def test_window_filter_and_render(self):
        out = self.run_build({2026: [
            entry('2026-11-16', 'Budget limit &amp; <code>more</code>', 'data-types="improvements"',
                  ('actions', 'account-management')),
            entry('2026-11-12', 'Budget for another label', labels=('copilot',)),
            entry('2026-11-10', 'Unrelated audit log change'),
            entry('2026-10-14', 'Budget on the first day'),
            entry('2026-10-13', 'Budget before the window')]})
        self.assertIn(f'| 2026-11-16 | Improvement | [Budget limit & more]({SITE}/changelog/2026-11-16-x/) |', out)
        self.assertIn('Budget on the first day', out)
        self.assertEqual(out.count('| 2026-'), 2)
        self.assertIn('built on 2026-11-23 and starts at 2026-10-14', out)
        self.assertIn('dated 2026-11-22 or later', out)
        self.assertIn(f'{SITE}/changelog/feed/', out)
        self.assertIn(f'- Account Management: {SITE}/changelog/?label=account-management', out)

    def test_matches_on_summary(self):
        out = self.run_build({2026: [entry('2026-11-10', 'Usage report change')]}, intro='Set a budget')
        self.assertIn('Usage report change', out)

    def test_entry_without_a_type_is_kept(self):
        self.assertIn('| 2026-11-10 | - | [Budget', self.run_build({2026: [entry('2026-11-10', 'Budget', 'data-types')]}))

    def test_window_spans_years(self):
        self.snapshot('2026-01-05T00:00:00+00:00')
        out = self.run_build({2026: [entry('2026-01-02', 'Budget new')], 2025: [entry('2025-12-20', 'Budget old')]},
                             datetime(2026, 1, 6, tzinfo=timezone.utc))
        self.assertLess(out.index('Budget new'), out.index('Budget old'))

    def test_new_year_page_may_not_exist_yet(self):
        self.snapshot('2025-12-30T00:00:00+00:00')
        pages = {2025: [entry('2025-12-20', 'Budget old')]}
        self.assertIn('Budget old', self.run_build(pages, datetime(2026, 1, 1, tzinfo=timezone.utc)))
        with self.assertRaises(urllib.error.HTTPError):
            self.run_build(pages, datetime(2026, 2, 1, tzinfo=timezone.utc))
        with self.assertRaises(urllib.error.HTTPError):
            self.run_build({2026: [entry('2026-01-02', 'Budget')]}, datetime(2026, 1, 3, tzinfo=timezone.utc))

    def test_label_used_only_last_year(self):
        self.snapshot('2026-01-05T00:00:00+00:00')
        out = self.run_build({2026: [entry('2026-01-02', 'Budget', labels=('copilot',))],
                              2025: [entry('2025-12-20', 'Budget old')]}, datetime(2026, 1, 6, tzinfo=timezone.utc))
        self.assertIn('Budget old', out)

    def test_refuses_empty_list(self):
        with self.assertRaises(ValueError):
            self.run_build({2026: [entry('2026-11-10', 'Unrelated')]})
        self.assertFalse((self.skill / 'changelog.md').exists())

    def test_refuses_changed_markup(self):
        for page in ('<p>redesigned</p>', entry('', 'Budget'), entry('2026-01-10', ''),
                     entry('2026-01-10', 'Budget').replace('data-labels', 'data-tags')):
            with self.subTest(page=page), self.assertRaisesRegex(ValueError, 'markup may have changed'):
                c.parse_year(page)

    def test_refuses_truncated_page(self):
        with self.assertRaisesRegex(ValueError, 'truncated'):
            c.parse_year(entry('2026-11-10', 'Budget'))

    def test_refuses_unknown_label(self):
        with self.assertRaisesRegex(ValueError, 'account-management'):
            self.run_build({2026: [entry('2026-11-10', 'Budget', labels=('copilot',))]})

    def test_skips_plugin_without_snapshot(self):
        (self.skill / 'references/SOURCE.json').unlink()
        with patch.object(c, 'get', self.fail):
            c.build(self.root, CONFIG, 'demo', NOW, c.Changelog(SITE))
        self.assertFalse((self.skill / 'changelog.md').exists())

    def test_one_failure_does_not_stop_the_others(self):
        config = {**CONFIG, 'plugins': {'a': {}, 'b': {}}}
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')
        built = []

        def build(root, config, name, now, changelog):
            built.append(name)
            if name == 'a':
                raise ValueError('boom')
        argv = ['x', '--repo-root', str(self.root), '--config', 'config.json']
        with patch.object(c, 'build', build), patch.object(sys, 'argv', argv), patch('sys.stderr', io.StringIO()):
            self.assertEqual(c.main(), 1)
        self.assertEqual(built, ['a', 'b'])


class GetTests(unittest.TestCase):
    def call(self, *results):
        class Response(io.BytesIO):
            def read(self):
                data = super().read()
                if data == b'cut':
                    raise http.client.IncompleteRead(data)
                return data
        results = [Response(r) if isinstance(r, bytes)
                   else urllib.error.HTTPError('u', r, 'x', None, io.BytesIO()) for r in results]
        with patch('urllib.request.urlopen', side_effect=results) as opened, patch('time.sleep'):
            try:
                return c.get('https://example.test/'), opened.call_count
            except urllib.error.HTTPError as error:
                return error.code, opened.call_count

    def test_retries(self):
        self.assertEqual(self.call(503, 429, b'ok'), ('ok', 3))
        self.assertEqual(self.call(b'cut', b'ok'), ('ok', 2))
        self.assertEqual(self.call(503, 503, 503, b'ok'), (503, 3))
        self.assertEqual(self.call(404, b'ok'), (404, 1))


if __name__ == '__main__':
    unittest.main()
