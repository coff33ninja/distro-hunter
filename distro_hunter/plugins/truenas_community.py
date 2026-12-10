from __future__ import annotations

import re

from distro_hunter.models import Candidate

NAME = "TrueNAS Community Edition"
PAGE_URL = "https://www.truenas.com/download-truenas-community-edition/"
ISO_RE = re.compile(
    r"https://(?:(?:download|iso|update(?:-public)?)\.sys\.truenas\.net)/"
    r"[^\s\"'<>]+?/TrueNAS[^/\"'<>]*?-(?P<ver>\d+\.\d+(?:\.\d+)?(?:-[A-Za-z0-9.]+)?)\.iso",
    re.IGNORECASE,
)


def _version_key(version: str) -> tuple:
    parts: list[object] = []
    for token in re.split(r"[.-]", version):
        if token.isdigit():
            parts.append((0, int(token), ""))
        else:
            parts.append((1, 0, token.lower()))
    return tuple(parts)


def discover(context) -> list[Candidate]:
    text = context.fetch_text(PAGE_URL)
    best_by_ver: dict[str, str] = {}
    for match in ISO_RE.finditer(text):
        url = match.group(0)
        version = match.group("ver")
        # keep first seen URL for a version
        best_by_ver.setdefault(version, url)
    if not best_by_ver:
        return []
    version = max(best_by_ver, key=_version_key)
    url = best_by_ver[version]
    return [
        Candidate(
            url=url,
            filename=url.rsplit("/", 1)[-1],
            version=version,
            arch="x86_64",
            source_page=PAGE_URL,
            notes=(
                "TrueNAS Community Edition ISO (latest stable release discovered "
                "from official download page)"
            ),
            priority=4,
        )
    ]
