import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import radar


def issue(repo="a/b", stars=1000, assignees=0, prs=(), comments=()):
    return {
        "number": 12, "title": "t", "url": "u", "createdAt": "2026-01-01T00:00:00Z",
        "assignees": {"totalCount": assignees},
        "repository": {"nameWithOwner": repo, "stargazerCount": stars},
        "timelineItems": {"nodes": [{"source": {"state": s}} for s in prs]},
        "comments": {"nodes": [{"body": c} for c in comments]},
    }


class RadarTest(unittest.TestCase):
    def test_free(self):
        self.assertTrue(radar.is_free(issue(prs=["CLOSED"], comments=["Thanks for the report"])))

    def test_taken(self):
        self.assertFalse(radar.is_free(issue(assignees=1)))
        self.assertFalse(radar.is_free(issue(prs=["OPEN"])))
        for text in ("Can I work on this?", "I\u2019d like to work on it", "/assign"):
            self.assertFalse(radar.is_free(issue(comments=[text])), text)

    def test_pick_limits_repositories(self):
        found = radar.pick([issue("a/b")] * 3 + [issue("c/d", stars=9000), issue("e/f", stars=10)], lambda repo: [])
        self.assertEqual([i["repository"]["nameWithOwner"] for i in found], ["c/d", "a/b", "a/b"])

    def test_named_by_a_pull_request(self):
        pull = {"title": "Fix it", "body": "", "headRefName": "patch"}
        self.assertFalse(radar.is_named(12, [pull, {**pull, "body": "see #123"}]))
        for change in ({"title": "Fix it to close #12"}, {"body": "x/issues/12"}, {"headRefName": "fix/12-it"}):
            self.assertTrue(radar.is_named(12, [{**pull, **change}]), change)
        self.assertEqual(radar.pick([issue()], lambda repo: [{**pull, "body": "Closes #12"}]), [])

    def test_title_cannot_break_the_table(self):
        self.assertEqual(radar.cell("a | b\n[x](y) <img>"), r"a \| b \[x\](y) \<img\>")


if __name__ == "__main__":
    unittest.main()
