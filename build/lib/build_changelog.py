#!/usr/bin/env python3
"""Write each docs plugin's changelog.md from the GitHub Changelog's year pages.

The changelog has no public git source or listing API, so nothing is pinned.
Each run lists entries for the plugin's labels from (docs snapshot date -
lookback_days) to now, where the snapshot date is upstream_committed_at in the
plugin's references/SOURCE.json. Docs lag the changelog, so the lookback keeps
recent entries the snapshot may not cover yet. Config lives in
build/changelog.json. Stdlib only.
"""
import argparse
import http.client
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

USER_AGENT = 'github-platform-skills-build'
TYPES = {'new-releases': 'New', 'improvements': 'Improvement', 'deprecations': 'Deprecation',
         'announcements': 'Announcement'}


def get(url, attempts=3):
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read().decode('utf-8')
        except (OSError, http.client.HTTPException) as error:
            # One plugin can need 150+ article requests, so ride out a blip.
            permanent = isinstance(error, urllib.error.HTTPError) and error.code < 500 and error.code != 429
            if permanent or attempt == attempts:
                raise
            time.sleep(2 * attempt)


class YearPage(HTMLParser):
    """Collects li[data-entry] items. Class names are build hashes, so only data-*, time and href are used."""

    def __init__(self):
        super().__init__()
        self.entries, self.label_names = [], {}
        self.depth, self.sink = 0, None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'li' and 'data-entry' in attrs:
            # data-types and data-labels have no value when the entry has none.
            self.entries.append({'date': '', 'path': '', 'title': '',
                                 'types': (attrs.get('data-types') or '').split(),
                                 'labels': (attrs.get('data-labels') or '').split()})
            self.depth = 1
        elif not self.depth:
            return
        elif tag == 'li':
            self.depth += 1
        elif tag == 'time':
            self.entries[-1]['date'] = (attrs.get('datetime') or '')[:10]
        elif tag == 'a':
            href = attrs.get('href') or ''
            if '?label=' in href:
                self.sink = ('label', href.split('?label=')[1])
            elif not self.entries[-1]['path']:
                self.entries[-1]['path'] = href
                self.sink = ('title', None)

    def handle_endtag(self, tag):
        if tag == 'a':
            self.sink = None
        elif tag == 'li' and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.sink:
            return
        kind, slug = self.sink
        if kind == 'title':
            self.entries[-1]['title'] += data
        else:
            self.label_names[slug] = self.label_names.get(slug) or data.strip()


def parse_year(page):
    parser = YearPage()
    parser.feed(page)
    parser.close()
    if not parser.entries:
        raise ValueError('no entries found, the page markup may have changed')
    for e in parser.entries:
        e['title'] = ' '.join(e['title'].split())
        if not (re.fullmatch(r'\d{4}-\d\d-\d\d', e['date']) and e['path'].startswith('/changelog/')
                and e['title'] and e['labels']):
            raise ValueError(f'incomplete entry, the page markup may have changed: {e}')
    # Catches a page that starts listing only its newest entries.
    oldest = min(e['date'] for e in parser.entries)
    if oldest[5:7] != '01':
        raise ValueError(f'oldest entry is {oldest}, expected one in January, the page may be truncated')
    return parser.entries, parser.label_names


class Changelog:
    def __init__(self, site):
        self.site = site
        self.years, self.summaries = {}, {}

    def year(self, year, now):
        if year not in self.years:
            try:
                self.years[year] = parse_year(get(f'{self.site}/changelog/{year}/'))
            except urllib.error.HTTPError as error:
                # A new year has no page until its first entry is posted.
                if error.code != 404 or (year, now.month) != (now.year, 1):
                    raise
                self.years[year] = [], {}
        return self.years[year]

    def since(self, start, now):
        entries, names = [], {}
        for year in range(now.year, start.year - 1, -1):
            page, page_names = self.year(year, now)
            entries += [e for e in page if e['date'] >= str(start)]
            names = {**page_names, **names}
        return entries, names

    def summary(self, path):
        if path not in self.summaries:
            query = urllib.parse.urlencode({'pathname': path})
            self.summaries[path] = json.loads(get(f'{self.site}/api/article/?{query}'))['meta']['intro'] or ''
        return self.summaries[path]


def render(title, site, labels, window_start, generated_at, rows):
    # The build date is UTC and usually runs before that day's entries are posted.
    feed_from = generated_at - timedelta(days=1)
    names = '\n'.join(f'- {name}: {site}/changelog/?label={slug}' for slug, name in labels.items())
    table = '\n'.join(f'| {r["date"]} | {r["type"]} | [{r["title"].replace("|", "/")}]({r["link"]}) |' for r in rows)
    return f"""<!-- Generated by build/lib/build_changelog.py from build/changelog.json. Do not edit. -->
# {title} changes newer than the docs snapshot

github/docs does not carry the GitHub Changelog. The bundled `references/` tree is a snapshot (see `upstream_committed_at` in `references/SOURCE.json`), and features often ship, change status or get renamed before the docs catch up.

This list was built on {generated_at} and starts at {window_start}. Where an entry and the docs disagree, the newer dated source wins; say which one you used and read the linked entry for scope and limits before relying on it.

For anything dated {feed_from} or later, also check the changelog feed, because the last two days here may be incomplete: {site}/changelog/feed/

The feed carries every label, 10 entries per page, with older entries on `?paged=2`, `?paged=3` and so on. Keep the items whose `changelog-label` category is one of these (the links are for a browser and show the current year only):

{names}

| Date | Type | Entry |
|---|---|---|
{table}
"""


def build(root, config, name, now, changelog):
    plugin = config['plugins'][name]
    skill = root / 'plugins' / name / 'skills' / name
    source = skill / 'references' / 'SOURCE.json'
    if not source.is_file():
        print(f'{name}: skipped, no {source.relative_to(root).as_posix()}')
        return
    snapshot = datetime.fromisoformat(json.loads(source.read_text(encoding='utf-8'))['upstream_committed_at'])
    start = (snapshot - timedelta(days=plugin.get('lookback_days', config['lookback_days']))).date()
    entries, names = changelog.since(start, now)
    missing = [slug for slug in plugin['labels'] if slug not in names]
    if missing:
        raise ValueError(f'{name}: no changelog entries use label(s) {", ".join(missing)}')
    match = re.compile(plugin['match'], re.I) if plugin.get('match') else None
    rows = []
    for e in entries:
        if not set(plugin['labels']) & set(e['labels']):
            continue
        if match and not (match.search(e['title']) or match.search(changelog.summary(e['path']))):
            continue
        rows.append({'date': e['date'], 'type': ', '.join(TYPES.get(t, t) for t in e['types']) or '-',
                     'title': e['title'], 'link': changelog.site + e['path']})
    if not rows:
        raise ValueError(f'{name}: no changelog entries since {start}, refusing to write an empty list')
    out = skill / 'changelog.md'
    labels = {slug: names[slug] for slug in plugin['labels']}
    out.write_text(render(plugin['title'], changelog.site, labels, start, now.date(), rows),
                   encoding='utf-8', newline='\n')
    print(f'{name}: {len(rows)} entries since {start}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--config', default='build/changelog.json')
    parser.add_argument('plugins', nargs='*', help='Plugin names; default is every plugin in the config')
    args = parser.parse_args()
    config = json.loads((args.repo_root / args.config).read_text(encoding='utf-8'))
    now = datetime.now(timezone.utc)
    changelog = Changelog(config['site'])
    failed = []
    for name in args.plugins or sorted(config['plugins']):
        try:
            build(args.repo_root, config, name, now, changelog)
        except Exception as error:
            failed.append(name)
            print(f'{name}: FAILED, list left as it was: {error!r}', file=sys.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
