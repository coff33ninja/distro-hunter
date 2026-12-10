import unittest
import urllib.error

from distro_hunter.checksums import resolve_expected_checksum
from distro_hunter.models import Candidate


class HttpErrorWeb:
    def fetch_links(self, url: str) -> list[str]:
        raise urllib.error.HTTPError(url, 404, "Not found", None, None)

    def fetch_text(self, url: str) -> str:
        raise urllib.error.HTTPError(url, 404, "Not found", None, None)


class ChecksumResolutionTests(unittest.TestCase):
    def test_unavailable_urllib_checksum_urls_are_skipped(self) -> None:
        candidate = Candidate(
            url="https://example.com/image.iso",
            filename="image.iso",
            source_page="https://example.com/downloads",
        )

        checksum = resolve_expected_checksum(HttpErrorWeb(), candidate, None)

        self.assertIsNone(checksum)


if __name__ == "__main__":
    unittest.main()
