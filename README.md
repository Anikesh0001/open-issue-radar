# Open Issue Radar

Good first issues that nobody has taken yet, in repositories with 500+ stars. Updated automatically every day.

Many "good first issue" lists are full of issues that already have a pull request. This one leaves out an issue when it has an assignee, an open or merged pull request, or a recent comment from someone asking to work on it.

<!-- radar:start -->
Last update: **2027-01-01**

### Python

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [The window list misses windows of Windows itself (Start, "Open with", firewall question)](https://github.com/CursorTouch/Windows-MCP/issues/929) | CursorTouch/Windows-MCP | 13,376 | 2026-12-31 |
| [Use the page's own heading when a market source's title is only its address](https://github.com/shuxiachai/academic-commercialization-agent/issues/1837) | shuxiachai/academic-commercialization-agent | 833 | 2026-12-31 |

### JavaScript

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [Open a shared film in Bengali (বাংলা)](https://github.com/fournarin/claymation/issues/358) | fournarin/claymation | 2,188 | 2026-12-31 |
| [Try the drawing page on a real iPad](https://github.com/fournarin/claymation/issues/355) | fournarin/claymation | 2,188 | 2026-12-31 |
| [The search of the board page says nothing to a screen reader, and the arrow keys do not reach what i](https://github.com/LeoBernazzoli/co-op/issues/714) | LeoBernazzoli/co-op | 985 | 2026-12-31 |
| [The relay does not say which version it is, nor when it started](https://github.com/LeoBernazzoli/co-op/issues/713) | LeoBernazzoli/co-op | 985 | 2026-12-31 |

### TypeScript

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [Use the shared logger in five more files](https://github.com/CoWork-OS/CoWork-OS/issues/1544) | CoWork-OS/CoWork-OS | 596 | 2026-12-31 |
| [Make the File deletion settings ready for translation](https://github.com/CoWork-OS/CoWork-OS/issues/1543) | CoWork-OS/CoWork-OS | 596 | 2026-12-31 |

### Kotlin

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [Fix Detekt MagicNumber findings: image editing (33 entries)](https://github.com/commons-app/apps-android-commons/issues/7727) | commons-app/apps-android-commons | 1,232 | 2026-12-31 |

<!-- radar:end -->

## How it works

[`radar.py`](radar.py) asks the GitHub API for issues from the last 14 days, filters them, and rewrites the lists above. [`data/history.csv`](data/history.csv) keeps the daily numbers: issues checked, and free issues found per language (at most two per repository).

A [GitHub Actions workflow](.github/workflows/radar.yml) runs it and commits the result, so **the daily commits in this repository are automated**.

The filter reads comments with a simple pattern and can miss a claim. Read the issue and the project's contributing guide before you start.

## Run it yourself

Python 3.9+, no dependencies:

```sh
GITHUB_TOKEN=$(gh auth token) python3 radar.py
python3 -m unittest discover tests
```
