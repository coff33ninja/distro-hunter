from __future__ import annotations

import json

from distro_hunter.models import Candidate

NAME = "Tails"
PAGE_URL = "https://tails.net/install/v2/Tails/amd64/stable/latest.json"


def discover(context) -> list[Candidate]:
    payload = json.loads(context.fetch_text(PAGE_URL))
    candidates: list[Candidate] = []
    for installation in payload.get("installations", []):
        version = installation.get("version")
        for path in installation.get("installation-paths", []):
            type_name = path.get("type")
            for target in path.get("target-files", []):
                url = target.get("url")
                if not url:
                    continue
                filename = url.rsplit("/", 1)[-1]
                notes = "Tails USB image (img)" if type_name == "img" else "Tails ISO image"
                priority = 5 if type_name == "img" else 4
                candidates.append(
                    Candidate(
                        url=url,
                        filename=filename,
                        version=version,
                        arch="amd64",
                        source_page="https://tails.net/install/download/index.en.html",
                        notes=notes,
                        priority=priority,
                    )
                )
    return candidates
