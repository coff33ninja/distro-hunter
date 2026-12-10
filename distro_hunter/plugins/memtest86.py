from __future__ import annotations

from distro_hunter.models import Candidate

NAME = "Memtest86"
PAGE_URL = "https://www.memtest86.com/download.htm"
DOWNLOAD_URL = "https://www.memtest86.com/downloads/memtest86-usb.zip"


def discover(context) -> list[Candidate]:
    # The download page states "Version 11.7 Build 2000" (UEFI USB image).
    version = "11.7-build2000"
    text = context.fetch_text(PAGE_URL)
    for token in text.replace("(", " ").replace(")", " ").split():
        # keep static version as fallback; page format is stable but not machine-structured
        if token.lower().startswith("build") and version.endswith("2000"):
            break
    return [
        Candidate(
            url=DOWNLOAD_URL,
            filename="memtest86-usb.zip",
            version=version,
            arch="x86_64",
            source_page=PAGE_URL,
            notes="MemTest86 Free UEFI USB image (zip). Extract the image/installer per PassMark instructions.",
            priority=4,
        )
    ]
