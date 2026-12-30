# Open Issue Radar

Good first issues that nobody has taken yet, in repositories with 500+ stars. Updated automatically every day.

Many "good first issue" lists are full of issues that already have a pull request. This one leaves out an issue when it has an assignee, an open or merged pull request, or a recent comment from someone asking to work on it.

<!-- radar:start -->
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
