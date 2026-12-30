# Open Issue Radar

Good first issues that nobody has taken yet, in repositories with 500+ stars. Updated automatically every day.

Many "good first issue" lists are full of issues that already have a pull request. This one leaves out an issue when it has an assignee, an open or merged pull request, or a recent comment from someone asking to work on it.

<!-- radar:start -->
Last update: **2026-12-31**

### Python

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [chain-lateral-to-datastore attaches compose-no-network-segmentation even when services declare netwo](https://github.com/OWASP/DockSec/issues/639) | OWASP/DockSec | 542 | 2026-12-30 |

### JavaScript

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [Open a shared film in Arabic (العربية)](https://github.com/fournarin/claymation/issues/289) | fournarin/claymation | 2,087 | 2026-12-30 |
| [feat(docs): add pre-commit hook and Husky integration guide](https://github.com/brunnojob/patchscope/issues/245) | brunnojob/patchscope | 609 | 2026-12-30 |
| [feat(cli): add --exclude-path \<glob\> flag to skip generated or vendored directories](https://github.com/brunnojob/patchscope/issues/241) | brunnojob/patchscope | 609 | 2026-12-30 |
| [feat(workbench): add severity filter chips and instant text search across parsed failures](https://github.com/brunnojob/cifuse/issues/147) | brunnojob/cifuse | 500 | 2026-12-30 |
| [feat(cli): add --format csv export for tracking recurring flaky CI signatures over time](https://github.com/brunnojob/cifuse/issues/142) | brunnojob/cifuse | 500 | 2026-12-30 |

### TypeScript

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [Painel da plataforma em inglês: os gráficos de uso mostram os números no formato brasileiro (1.234)](https://github.com/melgarafael/DeskcommCRM/issues/7485) | melgarafael/DeskcommCRM | 5,876 | 2026-12-30 |
| [Agente › Guardrails: clicar no nome dos campos de uma regra não leva ao campo](https://github.com/melgarafael/DeskcommCRM/issues/7484) | melgarafael/DeskcommCRM | 5,876 | 2026-12-30 |
| [Write a README for the Figma connector](https://github.com/CoWork-OS/CoWork-OS/issues/1468) | CoWork-OS/CoWork-OS | 594 | 2026-12-30 |
| [Give icon-only buttons a name for screen readers](https://github.com/CoWork-OS/CoWork-OS/issues/1466) | CoWork-OS/CoWork-OS | 594 | 2026-12-30 |
| [docs: add a guide for adding a Hetzner server](https://github.com/devopness/devopness/issues/4180) | devopness/devopness | 591 | 2026-12-30 |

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
