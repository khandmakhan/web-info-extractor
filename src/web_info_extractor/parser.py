from dataclasses import dataclass
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup


@dataclass
class PageInfo:
    title: str
    links: list[str]

    @property
    def link_count(self) -> int:
        return len(self.links)


def _resolve_link(base_url: str, href: str) -> str | None:
    href = href.strip()
    if not href or href.startswith("#") or any(c.isspace() for c in href):
        return None

    try:
        # Reject incomplete absolute URLs before urljoin can treat them as paths.
        reference = urlsplit(href)
        if reference.scheme and not reference.netloc:
            return None
        url = urljoin(base_url, href)
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            return None
        # Accessing port validates its syntax and range.
        _ = parts.port
    except ValueError:
        return None
    return url


def parse_html(html: str | bytes, base_url: str) -> PageInfo:
    """Extract the title and unique HTTP(S) links in document order."""
    if not html:
        return PageInfo("", [])
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    links: dict[str, None] = {}

    for anchor in soup.find_all("a", href=True):
        href = anchor.get("href")
        if isinstance(href, str):
            url = _resolve_link(base_url, href)
            if url:
                links[url] = None

    return PageInfo(title, list(links))
