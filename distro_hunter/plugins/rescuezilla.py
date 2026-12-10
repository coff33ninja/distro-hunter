from __future__ import annotations

import json
import re

from distro_hunter.models import Candidate

NAME = "Rescuezilla"
PAGE_URL = "https://api.github.com/repos/rescuezilla/rescuezilla/releases/latest"
ASSET_RE = re.compile(r"rescuezilla-(?P<ver>[\d.]+)-64bit\.resolute\.iso$", re.IGNORECASE)


def discover(context) -> list[Candidate]:
    payload = json.loads(context.fetch_text(PAGE_URL))
    candidates: list[Candidate] = []
    for asset in payload.get("assets", []):
        name = asset.get("name", "")
        match = ASSET_RE.search(name)
        if not match:
            continue
        url = asset.get("browser_download_url")
        if not url:
            continue
        candidates.append(
            Candidate(
                url=url,
                filename=name,
                version=match.group("ver"),
                arch="amd64",
                source_page="https://rescuezilla.com/download",
                notes="Rescuezilla recommended 64-bit Ubuntu Resolute build (GitHub release asset)",
                priority=5,
            )
        )
    return candidates
