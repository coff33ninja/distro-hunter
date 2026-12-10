from __future__ import annotations

import re

from distro_hunter.models import Candidate

NAME = "Clonezilla Live Stable"
PAGE_URL = "https://clonezilla.org/downloads/stable/data/CHECKSUMS.TXT"
DOWNLOAD_PAGE = "https://clonezilla.org/downloads/download.php?branch=stable"
ISO_RE = re.compile(r"(?P<name>clonezilla-live-(?P<ver>[\d.]+-\d+)-amd64\.iso)$", re.IGNORECASE)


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
        url = f"https://sourceforge.net/projects/clonezilla/files/clonezilla_live_stable/{version}/{filename}/download"
        candidates.append(
            Candidate(
                url=url,
                filename=filename,
                version=version,
                arch="amd64",
                source_page=DOWNLOAD_PAGE,
                notes="Stable Debian-based Clonezilla Live; SourceForge download mirror",
                priority=5,
            )
        )
    return candidates
