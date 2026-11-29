"""Refresh the open-source pull request list in README.md.

Runs daily from .github/workflows/update-readme.yml. It lists pull requests
by USER to public repositories USER does not own that have at least
MIN_STARS stars: merged ones and open ones, newest first by the date shown.
Closed, unmerged pull requests are left out. The list goes between the
oss-prs markers, followed by a "last checked" month, so the bot commits at
least once a month and GitHub keeps the schedule enabled.

Titles come from upstream and are not reviewed, so they are cleaned: dashes
become "-", Markdown characters are escaped, and a title with a URL is
skipped. The optional README_DENY secret holds a regular expression; a pull
request whose title or repository matches it is skipped. The pattern itself
is never printed.

Standard library only. On any failure the script exits with an error and
README.md is not touched.

Local check without writing: GITHUB_TOKEN=... python scripts/update_readme.py --dry-run
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

USER = "zakky8"
MIN_STARS = 100
LIMIT = 8
README = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "README.md")
START = "<!-- oss-prs:start -->"
END = "<!-- oss-prs:end -->"

QUERY = """
query($q: String!) {
  search(query: $q, type: ISSUE, first: 50) {
    nodes {
      ... on PullRequest {
        title
        url
        number
        state
        merged
        createdAt
        mergedAt
        repository { nameWithOwner stargazerCount isPrivate }
      }
    }
  }
}
"""


def fetch(token):
    search = f"author:{USER} is:pr -user:{USER} sort:created-desc"
    body = json.dumps({"query": QUERY, "variables": {"q": search}}).encode("utf-8")
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                data = json.load(response)
            if data.get("errors"):
                raise RuntimeError("GraphQL returned errors")
            return data["data"]["search"]["nodes"]
        except urllib.error.HTTPError as e:
            # A 401 or 403 will not fix itself; only server errors are retried.
            if e.code < 500 or attempt == 2:
                sys.exit(f"GitHub API request failed: HTTP {e.code}")
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError,
                RuntimeError, KeyError, TypeError) as e:
            if attempt == 2:
                sys.exit(f"GitHub API request failed: {type(e).__name__}")
        time.sleep(5 * (attempt + 1))


def clean(title):
    title = title.replace("–", "-").replace("—", "-")
    return re.sub(r"([\\`*_~\[\]<>])", r"\\\1", title)


def render(nodes, deny):
    entries, skipped = [], 0
    for pr in nodes:
        if not pr:
            continue
        repo = pr.get("repository")
        if not repo or repo["isPrivate"] or repo["stargazerCount"] < MIN_STARS:
            continue
        if pr["merged"]:
            label, date = "merged", pr["mergedAt"][:10]
        elif pr["state"] == "OPEN":
            label, date = "open since", pr["createdAt"][:10]
        else:
            continue
        title, name = pr["title"], repo["nameWithOwner"]
        if "://" in title or "www." in title.lower() or (deny and deny.search(f"{title} {name}")):
            skipped += 1
            continue
        line = f"- [{name}#{pr['number']}]({pr['url']}): {clean(title)} ({label} {date})"
        entries.append((date, line))
    entries.sort(key=lambda entry: entry[0], reverse=True)
    return [line for _, line in entries[:LIMIT]], skipped


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    deny = None
    pattern_text = os.environ.get("README_DENY", "").strip()
    if pattern_text:
        try:
            deny = re.compile(pattern_text, re.I)
        except re.error:
            sys.exit("README_DENY is not a valid regular expression")
    lines, skipped = render(fetch(token), deny)
    if skipped:
        print(f"Skipped {skipped} pull request(s) by the title filter")
    if not lines:
        sys.exit("No pull requests found; README.md left unchanged")
    month = datetime.now(timezone.utc).strftime("%Y-%m")
    block = "\n".join(lines) + f"\n\n<sub>Updated daily. Last checked {month}.</sub>"
    if "--dry-run" in sys.argv:
        print(block)
        return
    with open(README, encoding="utf-8") as f:
        text = f.read()
    marker = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not marker.search(text):
        sys.exit("oss-prs markers not found in README.md")
    updated = marker.sub(lambda _: f"{START}\n{block}\n{END}", text, count=1)
    if updated == text:
        print("README.md already up to date")
        return
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write(updated)
    print("README.md updated")


if __name__ == "__main__":
    main()
