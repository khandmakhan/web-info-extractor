import pytest

from web_info_extractor.parser import PageInfo, parse_html

BASE = "https://example.test/docs/index.html"


def test_title_and_absolute_links():
    html = """
    <title>  Directory  </title>
    <a href="http://one.test/">One</a>
    <a href=" https://two.test/about ">Two</a>
    """
    page = parse_html(html, BASE)

    assert page.title == "Directory"
    assert page.links == ["http://one.test/", "https://two.test/about"]
    assert page.link_count == 2


def test_missing_title_preserves_links():
    page = parse_html('<a href="/help">Help</a>', BASE)
    assert page == PageInfo("", ["https://example.test/help"])


@pytest.mark.parametrize("html", ["", b""])
def test_empty_html(html):
    page = parse_html(html, BASE)
    assert page == PageInfo("", [])
    assert page.link_count == 0


def test_no_valid_links():
    html = '<title>Info</title><a>Text</a><a href="">Blank</a><a href="#top">Top</a>'
    page = parse_html(html, BASE)
    assert page == PageInfo("Info", [])
    assert page.link_count == 0


def test_relative_urls_resolve_before_deduplication():
    html = """
    <a href="z">First</a>
    <a href="../a">Second</a>
    <a href="https://example.test/docs/z">First again</a>
    <a href="//cdn.test/file">Third</a>
    <a href="/a">Second again</a>
    """
    page = parse_html(html, BASE)
    assert page.links == [
        "https://example.test/docs/z",
        "https://example.test/a",
        "https://cdn.test/file",
    ]
    assert page.link_count == 3


@pytest.mark.parametrize(
    "href",
    [
        "mailto:user@example.test",
        "javascript:void(0)",
        "ftp://files.test/archive",
        "bad path",
        "https:///missing-host",
        "http://:80/path",
        "https://example.test:99999",
        "http://[broken",
    ],
)
def test_invalid_link_does_not_hide_later_valid_link(href):
    html = f'<a href="{href}">Skip</a><a href="/ok">Keep</a>'
    assert parse_html(html, BASE).links == ["https://example.test/ok"]
