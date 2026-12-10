from __future__ import annotations

import re

from distro_hunter.models import Candidate

NAME = "TrueNAS CORE"
INDEX_URL = "https://download-core.sys.truenas.net/"
ISO_RE = re.compile(
    r"(?P<path>(?:https://download-core\.sys\.truenas\.net/)?(?P<train>\d+\.\d+)/STABLE/(?P<rel>[^/]+)/x64/(?P<name>TrueNAS-(?P<ver>\d+\.\d+(?:\.\d+)?(?:-U\d+(?:\.\d+)?)?)\.iso))",
    re.IGNORECASE,
)


def _version_key(version: str) -> tuple:
    # examples: 13.0-U6.8, 13.3-U1.2
    m = re.match(r"^(?P<maj>\d+)\.(?P<min>\d+)(?:\.(?P<patch>\d+))?(?:-U(?P<u>\d+(?:\.\d+)?))?$", version, re.IGNORECASE)
    if not m:
        parts: list[object] = []
        for token in re.split(r"[.-]", version):
            parts.append((0, int(token), "") if token.isdigit() else (1, 0, token.lower()))
        return tuple(parts)
    maj = int(m.group("maj"))
    min_ = int(m.group("min"))
    patch = int(m.group("patch") or 0)
    u_raw = m.group("u")
    if u_raw is None:
        u_parts = (-1,)
    else:
        u_parts = tuple(int(p) for p in u_raw.split("."))
    return (maj, min_, patch, 0, u_parts)


def discover(context) -> list[Candidate]:
    text = context.fetch_text(INDEX_URL)
    best: Candidate | None = None
    seen: set[str] = set()
    for match in ISO_RE.finditer(text):
        name = match.group("name")
        version = match.group("ver")
        path = match.group("path")
        url = path if path.startswith("http") else f"https://download-core.sys.truenas.net/{path.lstrip('./')}"
        if url in seen:
            continue
        seen.add(url)
        candidate = Candidate(
            url=url,
            filename=name,
            version=version,
            arch="x86_64",
            source_page=INDEX_URL,
            notes="TrueNAS CORE ISO (latest stable release discovered from official download index)",
            priority=4,
        )
        if best is None or _version_key(version) > _version_key(best.version or ""):
            best = candidate
    return [best] if best else []
