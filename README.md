# Open Issue Radar

Good first issues that nobody has taken yet, in repositories with 500+ stars. Updated automatically every day.

Many "good first issue" lists are full of issues that already have a pull request. This one leaves out an issue when it has an assignee, an open or merged pull request, or a recent comment from someone asking to work on it.

<!-- radar:start -->
Last update: **2026-12-30**

### Python

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [PDF chunks have NULL start\_byte/end\_byte](https://github.com/chunkhound/chunkhound/issues/839) | chunkhound/chunkhound | 1,513 | 2026-12-30 |
| [Read "\*\*Phase 1\*\* (2026–2028): …" and "Milestone 1" correctly as the first step in the brief](https://github.com/shuxiachai/academic-commercialization-agent/issues/1683) | shuxiachai/academic-commercialization-agent | 797 | 2026-12-30 |
| [Don't cut a long conclusion in the middle of a word on the conclusion card](https://github.com/shuxiachai/academic-commercialization-agent/issues/1681) | shuxiachai/academic-commercialization-agent | 797 | 2026-12-30 |
| [mcp-install: add an Augment (Auggie CLI) target](https://github.com/Aletheore/Aletheore/issues/2583) | Aletheore/Aletheore | 767 | 2026-12-30 |
| [Messaging: read Spring's @RabbitListener and @JmsListener](https://github.com/Aletheore/Aletheore/issues/2582) | Aletheore/Aletheore | 767 | 2026-12-30 |
| [Link the CWE of a finding to its description](https://github.com/martian56/redcell/issues/1227) | martian56/redcell | 563 | 2026-12-30 |
| [Link a finding on the Findings page to the run that found it](https://github.com/martian56/redcell/issues/1226) | martian56/redcell | 563 | 2026-12-30 |

### JavaScript

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [💡Hide playlists fully consisting of videos from a blocked channel](https://github.com/code-charity/youtube/issues/4607) | code-charity/youtube | 4,748 | 2026-12-29 |
| [💡 End of video suggestions back to 12 instead of 3.](https://github.com/code-charity/youtube/issues/4606) | code-charity/youtube | 4,748 | 2026-12-29 |
| [A jellyfish: a new scene for the playground](https://github.com/fournarin/claymation/issues/272) | fournarin/claymation | 1,967 | 2026-12-30 |
| [A birthday cake: a new scene for the playground](https://github.com/fournarin/claymation/issues/270) | fournarin/claymation | 1,967 | 2026-12-30 |
| [feat(workbench): add diff line-range jump and collapsible file groups](https://github.com/brunnojob/patchscope/issues/202) | brunnojob/patchscope | 608 | 2026-12-30 |
| [feat(rules): detect package.json lifecycle scripts (postinstall / preinstall) added in PRs](https://github.com/brunnojob/patchscope/issues/196) | brunnojob/patchscope | 608 | 2026-12-30 |

### TypeScript

Nothing free today.

### Kotlin

Nothing free today.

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
