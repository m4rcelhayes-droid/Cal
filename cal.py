"""Print a short activity report for a public GitHub repository."""
import json
import re
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen


def summarize(repo, items):
    lines = [f"Cal | {repo} | Recently updated open work"]
    for item in items:
        kind = "PR" if "pull_request" in item else "Issue"
        title = " ".join("".join(c for c in item["title"] if c.isprintable()).split())
        lines.append(f'{kind} #{item["number"]}  {title}')
        lines.append(f'  {item["html_url"]}')
    if not items:
        lines.append("No open issues or pull requests.")
    return "\n".join(lines)


def brief(repo):
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", repo) or repo.split("/")[1] in (".", ".."):
        raise SystemExit("Use OWNER/REPO.")
    url = f"https://api.github.com/repos/{repo}/issues?state=open&sort=updated&direction=desc&per_page=5"
    request = Request(url, headers={"User-Agent": "Cal-GitHub-Brief"})
    try:
        with urlopen(request, timeout=10) as response:
            return summarize(repo, json.load(response))
    except (URLError, TimeoutError, ValueError) as error:
        raise SystemExit(f"Could not load {repo}. Check access and rate limits. {error}") from error


if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python cal.py [OWNER/REPO]")
    print(brief(sys.argv[1] if len(sys.argv) == 2 else "m4rcelhayes-droid/Cal"))
