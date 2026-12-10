from __future__ import annotations

import re

from distro_hunter.models import Candidate

NAME = "Hiren's BootCD PE"
PAGE_URL = "https://www.hirensbootcd.org/download/"
ISO_RE = re.compile(r"HBCD_PE_x64_v(?P<ver>[\d.]+)\.iso", re.IGNORECASE)


def discover(context) -> list[Candidate]:
    text = context.fetch_text(PAGE_URL)
    match = ISO_RE.search(text)
    if not match:
        # fallback to the stable redirect filename
        version = "latest"
        filename = "HBCD_PE_x64.iso"
    else:
        version = match.group("ver")
        filename = f"HBCD_PE_x64_v{version}.iso"
    url = "https://www.hirensbootcd.org/files/HBCD_PE_x64.iso"
    return [
        Candidate(
            url=url,
            filename=filename,
            version=version,
            arch="x86_64",
            source_page=PAGE_URL,
            notes="Hiren's BootCD PE x64 ISO (official redirect URL). Verify SHA-256 from download page when possible.",
            priority=4,
        )
    ]
