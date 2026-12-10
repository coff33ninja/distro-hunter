from __future__ import annotations

import re

from distro_hunter.models import Candidate

NAME = "Proxmox VE"
PAGE_URL = "https://www.proxmox.com/en/downloads/proxmox-virtual-environment/iso"
ISO_RE = re.compile(
    r"href=\"(?P<url>https://enterprise\.proxmox\.com/iso/proxmox-ve_(?P<ver>[\d.]+-\d+)\.iso)\"",
    re.IGNORECASE,
)


def discover(context) -> list[Candidate]:
    text = context.fetch_text(PAGE_URL)
    candidates: list[Candidate] = []
    seen: set[str] = set()
    for match in ISO_RE.finditer(text):
        url = match.group("url")
        if url in seen:
            continue
        seen.add(url)
        version = match.group("ver")
        candidates.append(
            Candidate(
                url=url,
                filename=url.rsplit("/", 1)[-1],
                version=version,
                arch="amd64",
                source_page=PAGE_URL,
                notes="Proxmox VE ISO installer (official enterprise download URL; torrent also available on page).",
                priority=4,
            )
        )
    # prefer newest-looking by version string sort fallback (best-effort)
    return sorted(candidates, key=lambda c: c.version or "", reverse=True)
