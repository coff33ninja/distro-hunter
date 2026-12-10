import json
import unittest

from distro_hunter.plugins import rescuezilla, tails, truenas_community


class StubContext:
    def __init__(self, payloads: dict[str, str]) -> None:
        self.payloads = payloads

    def fetch_text(self, url: str) -> str:
        return self.payloads[url]


class AddedPluginTests(unittest.TestCase):
    def test_rescuezilla_reads_latest_release_from_text_context(self) -> None:
        download_url = (
            "https://github.com/rescuezilla/rescuezilla/releases/download/2.6.2/"
            "rescuezilla-2.6.2-64bit.resolute.iso"
        )
        context = StubContext(
            {
                rescuezilla.PAGE_URL: json.dumps(
                    {
                "assets": [
                    {
                        "name": "rescuezilla-2.6.2-64bit.resolute.iso",
                        "browser_download_url": download_url,
                    },
                    {
                        "name": "rescuezilla_2.6.2-1_all.deb",
                        "browser_download_url": "https://example.com/rescuezilla.deb",
                    },
                ]
                    }
                )
            }
        )

        candidates = rescuezilla.discover(context)

        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0].url, download_url)
        self.assertEqual(candidates[0].version, "2.6.2")

    def test_tails_reads_image_candidates_from_text_context(self) -> None:
        img_url = "https://download.tails.net/tails/stable/tails-amd64-7.19/tails-amd64-7.19.img"
        iso_url = "https://download.tails.net/tails/stable/tails-amd64-7.19/tails-amd64-7.19.iso"
        context = StubContext(
            {
                tails.PAGE_URL: json.dumps(
                    {
                        "installations": [
                            {
                                "version": "7.19",
                                "installation-paths": [
                                    {"type": "img", "target-files": [{"url": img_url}]},
                                    {"type": "iso", "target-files": [{"url": iso_url}]},
                                ],
                            }
                        ]
                    }
                )
            }
        )

        candidates = tails.discover(context)

        self.assertEqual([candidate.url for candidate in candidates], [img_url, iso_url])
        self.assertEqual(
            [candidate.filename for candidate in candidates],
            ["tails-amd64-7.19.img", "tails-amd64-7.19.iso"],
        )

    def test_truenas_community_selects_highest_numeric_version(self) -> None:
        context = StubContext(
            {
                truenas_community.PAGE_URL: """\
https://iso.sys.truenas.net/TrueNAS-9/9.9.0/TrueNAS-9.9.0.iso
https://iso.sys.truenas.net/TrueNAS-9/9.10.0/TrueNAS-9.10.0.iso"""
            }
        )

        candidates = truenas_community.discover(context)

        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0].version, "9.10.0")


if __name__ == "__main__":
    unittest.main()
