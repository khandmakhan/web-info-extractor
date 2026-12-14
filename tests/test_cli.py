from unittest.mock import Mock

import pytest
import requests

from web_info_extractor.cli import WebInfoExtractor, main
from web_info_extractor.parser import PageInfo

URL = "https://example.test/"


@pytest.fixture
def extract(monkeypatch):
    monkeypatch.setattr("builtins.input", Mock(return_value=f"  {URL}  "))
    mock_extract = Mock()
    monkeypatch.setattr(WebInfoExtractor, "extract", mock_extract)
    return mock_extract


def test_success_prints_title_count_and_ordered_links(extract, capsys):
    extract.return_value = PageInfo("Docs", [URL + "z", URL + "a"])

    assert main() == 0
    extract.assert_called_once_with(URL)
    output = capsys.readouterr()
    assert output.out == (
        "Title: Docs\nUnique links: 2\n"
        "https://example.test/z\nhttps://example.test/a\n"
    )
    assert output.err == ""


def test_eof_stops_before_extraction(monkeypatch, extract, capsys):
    monkeypatch.setattr("builtins.input", Mock(side_effect=EOFError))

    assert main() == 1
    extract.assert_not_called()
    output = capsys.readouterr()
    assert output.out == ""
    assert output.err == "No URL provided.\n"


def test_request_error_prints_reason_to_stderr(extract, capsys):
    extract.side_effect = requests.RequestException("Connection refused")

    assert main() == 1
    extract.assert_called_once_with(URL)
    output = capsys.readouterr()
    assert output.out == ""
    assert output.err == "Could not retrieve the page: Connection refused\n"
