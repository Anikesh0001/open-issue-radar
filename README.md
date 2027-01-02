# Open Issue Radar

Good first issues that nobody has taken yet, in repositories with 500+ stars. Updated automatically every day.

Many "good first issue" lists are full of issues that already have a pull request. This one leaves out an issue when it has an assignee, an open or merged pull request, or a recent comment from someone asking to work on it.

<!-- radar:start -->
Last update: **2027-01-02**

### Python

Nothing free today.

### JavaScript

| Issue | Repository | Stars | Opened |
|---|---|--:|---|
| [Teach the creatures to sing](https://github.com/fournarin/claymation/issues/457) | fournarin/claymation | 2,378 | 2027-01-02 |
| [Teach the creatures to get dizzy](https://github.com/fournarin/claymation/issues/456) | fournarin/claymation | 2,378 | 2027-01-02 |
| [With CLAUDE\_CONFIG\_DIR set, the team sees a plan only when it is presented, not while it is written](https://github.com/LeoBernazzoli/co-op/issues/1247) | LeoBernazzoli/co-op | 1,097 | 2027-01-02 |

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
