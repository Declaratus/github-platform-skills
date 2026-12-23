# GitHub Changelog entries newer than the docs snapshots

Status: accepted, 2026-11-23. Shipped in #8 and #10. Source changed 2026-12-23 after GitHub moved the blog, see below.

## Decision

Generate each docs plugin's `changelog.md` from the GitHub Changelog's year pages with one shared script, `build/lib/build_changelog.py`, driven by `build/changelog.json`. The daily refresh workflow runs it after the docs rebuild, so changelog updates land in the same refresh PR as the docs. No standalone changelog skill, and no hand-maintained seed lists.

## What exists upstream (checked 2026-12-23)

Around 2026-12-02 the blog moved from WordPress on `github.blog` to a new site on `blog.github.com`. The WordPress REST API this build used is gone (404), and the per-label feeds redirect to the unfiltered one. The daily refresh failed from 2026-12-02 until the build moved to the sources below.

| Source | Result |
|---|---|
| `https://blog.github.com/changelog/<year>/` | HTML, every entry of the year in one request, back to 2018. Date, title, link, type and labels, no summary. 978 entries for 2026. |
| `https://blog.github.com/api/article/?pathname=/changelog/<slug>/` | JSON for one entry: `intro`, `publishedAt`, `changeTypes`, `labels`, markdown `body`. Linked from each entry page but not documented. No listing. |
| `https://blog.github.com/changelog/feed/` | RSS with full bodies, types and labels, 10 items per page, `?paged=N` back to 2018. `?label=` is ignored. |
| `https://blog.github.com/changelog/?label=<slug>` | HTML filtered for a browser, current year only. The other entries are still in the markup, marked `hidden`. |
| `https://blog.github.com/sitemap-changelog.xml` | Every entry URL with a timestamp, nothing else |

The build reads the year pages, and calls the article API only for plugins with a `match` regex, for entries whose title did not match. That reproduces the old filter: every entry in the billing and migrations lists built from the REST API on 2026-12-01 is still there. A year from the feed would take about 98 requests, and its timestamps are UTC, so some entries (57 of 978 in 2026) land on the day after the date the site shows.

No public git source turned up. `github/changelog`, `github/blog` and `github/blog.github.com` return 404 via `gh api`, the site's pages and scripts name no repo, `github/roadmap` only tracks plans in issues, and the `CHANGELOG.md` in `github/docs` records docs-team edits. The GitHub MCP server documents no changelog tool. Third-party mirrors exist (`garysassano/news-archive` commits the entries as JSONL), but none is a safe build dependency.

Nothing here is pinnable the way a github/docs commit is. Entries can be edited after publication and there is no revision id. The generated file records its window start and build date instead, and the refresh PR diff shows what changed.

## Labels

Current labels with useful counts: `copilot` (861), `application-security` (715), `platform-governance` (517), `collaboration-tools` (483), `enterprise-management-tools` (429), `actions` (397), `ecosystem-and-accessibility` (299), `supply-chain-security` (292), `community-engagement` (219), `client-apps` (215), `account-management` (184), `projects-and-issues` (136).

There is no billing label. The slugs to use are `account-management` and `enterprise-management-tools`. `enterprise-management-tools` is broad and carries a lot of Copilot admin news, so the billing config adds a `match` regex over title and summary. It still lets a few non-billing entries through (for example "EMU deletions fix"), which is cheap compared to missing a budget or SKU change.

Plugin mapping in `build/changelog.json`:

| Plugin | Labels | Extra |
|---|---|---|
| github-projects-issues-docs | `projects-and-issues` | |
| github-billing-docs | `account-management`, `enterprise-management-tools` | `match` regex |
| github-code-security-docs | `application-security`, `supply-chain-security` | 180 day lookback |

The script skips a plugin that has no `references/SOURCE.json` yet, so billing and code security can sit in the config before their branches merge.

## Window

Each list starts `lookback_days` before the plugin's docs snapshot date (`upstream_committed_at`) and ends at the build date. The lookback exists because docs lag the changelog by more than the gap between snapshot and today: the Nov 2026 `content/issues` snapshot does not mention hierarchy view at all, and it went GA on 2026-03-19. Default lookback is 365 days. Code security uses 180 because its labels are busy (151 entries in 180 days, about 28 KB).

Sizes from the prototype run: projects-issues 35 entries (7 KB), billing 31 (6 KB), code security 151 (28 KB).

## Why per-plugin generated files

A standalone changelog skill would compete with the docs skills for triggering. The question that needs it ("how do I set a budget on a cost center") already triggers the billing docs skill, and a second skill with a generic "what changed recently" description will either not load or load for everything. Keeping the list next to SKILL.md means the skill that triggers already has it.

A single shared file across plugins does not work either. Plugins install independently, so a file in one plugin cannot be relied on from another, and copying a shared file into each plugin is what the generator already does, just without the per-plugin filtering.

Per-plugin files generated from one script and one config give the same SKILL.md wording everywhere, no hand-curated seed lists to drift, and one place to add a plugin.

## SKILL.md wording

Each docs SKILL.md keeps a short "Check for newer changes first" section pointing at `changelog.md`: the list covers up to its build date, and the feed it names covers anything after, filtered by the labels it lists. The projects-issues SKILL.md on this branch shows the wording.

## Open questions

- github-copilot-docs has no changelog file and instead tells the agent to fetch live pages. Adding `copilot` to the config would give it a list, but that label averages over 2 entries a day, so it needs a short lookback (60 to 90 days) or a `match` filter. Left out of the prototype.
- None of this is a documented API, so a redesign can break the parser. It refuses a page with no entries, an entry missing its date, title, link or labels, or no entry from January (a sign the page is cut short). A plugin that fails keeps its last good list and the others still build. The refresh workflow then opens the docs PR anyway, says so in the PR, and ends red. The fallback is paging the RSS feed.
- Changelog entries change daily, so the refresh PR will open most days even when the docs pins do not move. That is the point, but it is more PR traffic than today.
- billing and code-security branches each carry a hand-written `changelog.md`. When they merge, delete those and run `python3 build/lib/build_changelog.py`.
