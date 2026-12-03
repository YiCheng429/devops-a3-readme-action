#!/usr/bin/env python3
"""Rewrite the section between the AUTO-UPDATE markers in README.md.

Shows: last-updated time (Asia/Taipei), the latest commits (git log) and the
open issues (GitHub REST API). Only README.md is modified, and only between
the markers. Standard library only.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

START = "<!-- AUTO-UPDATE:START -->"
END = "<!-- AUTO-UPDATE:END -->"
README = Path(os.environ.get("README_PATH", "README.md"))
REPO = os.environ.get("GITHUB_REPOSITORY", "YiCheng429/devops-a3-readme-action")
TOKEN = os.environ.get("REPO_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
TZ = ZoneInfo("Asia/Taipei")


def latest_commits(n=5):
    fmt = "%h%x1f%s%x1f%an%x1f%cI"
    try:
        out = subprocess.run(
            ["git", "log", f"-n{n}", f"--pretty=format:{fmt}"],
            check=True, capture_output=True, text=True,
        ).stdout
    except Exception as exc:  # no git history / not a repo
        return [f"- _無法讀取 git log：{exc}_"]
    rows = []
    for line in out.splitlines():
        sha, subject, author, iso = line.split("\x1f")
        when = datetime.fromisoformat(iso).astimezone(TZ).strftime("%Y-%m-%d %H:%M")
        subject = subject.replace("|", "\\|")
        rows.append(f"- [`{sha}`](https://github.com/{REPO}/commit/{sha}) {subject} — {author}（{when}）")
    return rows or ["- _目前沒有 commit_"]


def open_issues(n=5):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/issues?state=open&per_page=30",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "update-readme-script"},
    )
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.load(resp)
    except Exception as exc:
        return [f"- _無法取得 issue 清單：{exc}_"]
    issues = [i for i in data if "pull_request" not in i][:n]
    return [f"- [#{i['number']}]({i['html_url']}) {i['title']}" for i in issues] or ["- _目前沒有 open issue_"]


def build_block():
    now = datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S")
    parts = [
        f"**最後更新時間（Asia/Taipei）：{now}**",
        "",
        "### 最新 5 筆 commit",
        *latest_commits(),
        "",
        "### Open issues",
        *open_issues(),
    ]
    return "\n".join(parts)


def main():
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"markers {START} / {END} not found in {README}")
    new = pattern.sub(lambda _m: f"{START}\n{build_block()}\n{END}", text, count=1)
    README.write_text(new, encoding="utf-8")
    print("README updated")


if __name__ == "__main__":
    main()
