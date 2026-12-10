from __future__ import annotations

import re

from distro_hunter.models import Candidate

NAME = "GParted Live"
PAGE_URL = "https://gparted.org/gparted-live/stable/CHECKSUMS.TXT"
DOWNLOAD_PAGE = "https://gparted.org/download.php"
ISO_RE = re.compile(r"(?P<name>gparted-live-(?P<ver>[\d.]+-\d+)-amd64\.iso)$", re.IGNORECASE)


def discover(context) -> list[Candidate]:
    candidates: list[Candidate] = []
    seen: set[str] = set()
    for line in context.fetch_text(PAGE_URL).splitlines():
        match = ISO_RE.search(line.strip())
        if not match:
            continue
        filename = match.group("name")
        if filename in seen:
            continue
        seen.add(filename)
        version = match.group("ver")
        url = f"https://downloads.sourceforge.net/gparted/gparted-live-stable/{version}/{filename}"
        candidates.append(
            Candidate(
                url=url,
                filename=filename,
                version=version,
                arch="amd64",
                source_page=DOWNLOAD_PAGE,
                notes="Stable GParted Live amd64 image",
                priority=5,
            )
        )
    return candidates
