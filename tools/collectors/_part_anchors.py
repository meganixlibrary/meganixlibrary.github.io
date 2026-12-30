"""The anchors that upstream's pages have, for the parts of a long page.

common.py cuts the long pages when a source has all its pages. It then asks, page after page and heading after heading,
for the anchor that upstream's page has where a part starts, and gives only the heading. So what a collector knows about
the headings of a page is kept here until then, in the same order.
"""
from __future__ import annotations

import re
import sys
from collections.abc import Callable, Iterable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import MAX_PAGE, headings  # noqa: E402


def plain(heading: str) -> str:
    """A heading as common.py passes it: without links, backticks and stars."""
    return re.sub(r"\[([^\]]*)\]\([^)]*\)|[`*]", lambda m: m[1] or "", heading).strip()


class Anchors:
    def __init__(self, default: Callable[[str], str]):
        self.default = default                    # the anchor of a heading that nothing else is known about
        self.known: list[tuple[str, str]] = []    # (heading, anchor) of the pages that may be cut, in the order of the pages
        self.at = 0

    def page(self, body: str, anchor: Callable[[str], str] | None = None, anchors: Iterable[str] | None = None) -> None:
        """To call with every page that goes to Collector.page, in that order. Either anchor(heading) gives the anchor of a
        heading, or anchors has one for every heading below the title, in the order of the page."""
        if len(body) < MAX_PAGE - 2000:   # common.py doesn't cut it
            return
        found = [plain(h[2]) for h in headings(body) if h[0] > 0]
        given = list(anchors) if anchors is not None else [(anchor or self.default)(h) for h in found]
        assert len(given) == len(found), f"{len(found)} headings, {len(given)} anchors"
        self.known += zip(found, given)

    def __call__(self, heading: str) -> str:
        for i in range(self.at, len(self.known)):
            if self.known[i][0] == heading:
                self.at = i + 1
                return self.known[i][1]
        return self.default(heading)
