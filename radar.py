"""Find beginner-friendly GitHub issues that nobody is working on yet, and write them to README.md.

  GITHUB_TOKEN=... python3 radar.py [--if-missing]

--if-missing: do nothing when today already has a row in data/history.csv.
Standard library only.
"""
import csv
import json
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
HISTORY = ROOT / "data" / "history.csv"
LANGUAGES = ("Python", "JavaScript", "TypeScript", "Kotlin")
MIN_STARS = 500
MAX_AGE_DAYS = 14
PER_LANGUAGE = 10
PAGES = 8  # of 50 issues, per language
SKIP = {"lingdojo/kana-dojo"}  # hundreds of generated template issues
START, END = "<!-- radar:start -->", "<!-- radar:end -->"

QUERY = """query($q:String!,$after:String){search(query:$q,type:ISSUE,first:50,after:$after){
 pageInfo{hasNextPage endCursor} nodes{... on Issue{
 number title url createdAt assignees{totalCount}
 repository{nameWithOwner stargazerCount isArchived}
 comments(last:10){nodes{body}}
 timelineItems(last:40,itemTypes:[CROSS_REFERENCED_EVENT,CONNECTED_EVENT]){nodes{
  ... on CrossReferencedEvent{source{... on PullRequest{state}}}
  ... on ConnectedEvent{subject{... on PullRequest{state}}}}}}}}}"""

# The timeline of an issue does not list every pull request that names it, so these are read too
PULLS = """query($o:String!,$r:String!){repository(owner:$o,name:$r){
 pullRequests(states:OPEN,first:100,orderBy:{field:CREATED_AT,direction:DESC}){nodes{title body headRefName}}}}"""

CLAIM = re.compile(
    r"(?:\b|(?=/))(i'?d (like|love) to (work|take)|i'?ll (take|work)|i will (take|work)|working on (this|it)"
    r"|assign (this|me|it)|/assign|can i (work|take|pick)|pick (it|this) up|i('?m| am) going to|submit (the|a) pr)",
    re.I,
)


def ask(query, variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "open-issue-radar"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        answer = json.load(response)
    if answer.get("errors"):
        raise SystemExit(f"GitHub search failed: {answer['errors']}")
    return answer["data"]


def search(language, since):
    q = (
        f'is:issue is:open no:assignee -linked:pr archived:false language:{language} '
        f'label:"good first issue" created:>={since} comments:<4 sort:created-desc'
    )
    issues, after = {}, None
    for _ in range(PAGES):
        page = ask(QUERY, {"q": q, "after": after})["search"]
        issues.update({node["url"]: node for node in page["nodes"] if node})
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    return list(issues.values())


def is_free(issue):
    """No assignee, no open or merged pull request, and nobody asked for it in the last comments."""
    if issue["assignees"]["totalCount"]:
        return False
    for node in issue["timelineItems"]["nodes"]:
        pr = node.get("source") or node.get("subject") or {}
        if pr.get("state") in ("OPEN", "MERGED"):
            return False
    return not any(CLAIM.search(c["body"].replace("\u2019", "'")) for c in issue["comments"]["nodes"])


def open_pulls(repo):
    owner, name = repo.split("/")
    return ask(PULLS, {"o": owner, "r": name})["repository"]["pullRequests"]["nodes"]


def is_named(number, pulls):
    """An open pull request names the issue in its title, text or branch."""
    text = re.compile(rf"(?:#|/issues/){number}\b")
    branch = re.compile(rf"(?<!\d){number}(?!\d)")
    return any(text.search(f"{p['title']}\n{p['body']}") or branch.search(p["headRefName"]) for p in pulls)


def pick(issues, pulls_of=open_pulls):
    """Free issues in known repositories: at most two per repository, most stars first."""
    seen, out, pulls = {}, [], {}
    for issue in sorted(issues, key=lambda i: -i["repository"]["stargazerCount"]):
        name = issue["repository"]["nameWithOwner"]
        if name in SKIP or issue["repository"]["stargazerCount"] < MIN_STARS or seen.get(name, 0) == 2:
            continue
        if not is_free(issue):
            continue
        if name not in pulls:
            pulls[name] = pulls_of(name)
        if is_named(issue["number"], pulls[name]):
            continue
        seen[name] = seen.get(name, 0) + 1
        out.append(issue)
    return out


def cell(text):
    """Issue titles are written by strangers: keep them plain text inside a table."""
    text = " ".join(text.split())[:100]
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", text)


def render(today, found):
    lines = [START, f"Last update: **{today}**", ""]
    for language, issues in found.items():
        lines += [f"### {language}", ""]
        if not issues:
            lines += ["Nothing free today.", ""]
            continue
        lines += ["| Issue | Repository | Stars | Opened |", "|---|---|--:|---|"]
        for i in issues[:PER_LANGUAGE]:
            repo = i["repository"]
            lines.append(
                f"| [{cell(i['title'])}]({i['url']}) | {repo['nameWithOwner']} "
                f"| {repo['stargazerCount']:,} | {i['createdAt'][:10]} |"
            )
        lines.append("")
    return "\n".join(lines + [END])


def main():
    now = datetime.now(ZoneInfo("Asia/Kolkata"))
    today = now.date().isoformat()
    rows = list(csv.DictReader(HISTORY.open())) if HISTORY.exists() else []
    if "--if-missing" in sys.argv and any(r["date"] == today for r in rows):
        print(f"{today} is already done")
        return
    since = (now.date() - timedelta(days=MAX_AGE_DAYS)).isoformat()
    with ThreadPoolExecutor(4) as pool:
        batches = list(pool.map(lambda language: search(language, since), LANGUAGES))
    if not any(batches):
        raise SystemExit("GitHub returned no issues at all, so nothing was written")
    with ThreadPoolExecutor(4) as pool:
        found = dict(zip(LANGUAGES, pool.map(pick, batches)))

    text = README.read_text()
    before, after = text.split(START)[0], text.split(END)[1]
    README.write_text(before + render(today, found) + after)

    row = {"date": today, "checked": sum(map(len, batches)), **{k: len(v) for k, v in found.items()}}
    rows = [r for r in rows if r["date"] != today] + [row]
    HISTORY.parent.mkdir(exist_ok=True)
    with HISTORY.open("w", newline="") as f:
        writer = csv.DictWriter(f, ["date", "checked", *LANGUAGES], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(row)


if __name__ == "__main__":
    main()
