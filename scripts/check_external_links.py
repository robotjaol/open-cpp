#!/usr/bin/env python3
"""Check that every http(s) link in the Markdown files answers.

This needs internet access, so it runs in CI (see .github/workflows) and not
in the offline structure audit. A link counts as broken on HTTP 404/410 or on
a network error. 403/429 are reported as warnings (some sites block bots).
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s)>\]`\"']+")


def check(url: str) -> tuple[str, str]:
    request = urllib.request.Request(url, headers={"User-Agent": "open-cpp-link-check"}, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return "ok", str(response.status)
    except urllib.error.HTTPError as error:
        return ("warn" if error.code in (403, 429) else "broken"), str(error.code)
    except (urllib.error.URLError, TimeoutError) as error:
        return "broken", str(error)


def main() -> int:
    urls: dict[str, list[str]] = {}
    for path in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in path.parts or "build" in path.parts:
            continue
        for url in URL_RE.findall(path.read_text(encoding="utf-8")):
            urls.setdefault(url.rstrip(".,;"), []).append(str(path.relative_to(REPO_ROOT)))
    broken = 0
    for url, files in sorted(urls.items()):
        status, detail = check(url)
        if status != "ok":
            print(f"[{status.upper()}] {url} ({detail}) used in {', '.join(sorted(set(files)))}")
        broken += status == "broken"
    print(f"Checked {len(urls)} URLs, {broken} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
